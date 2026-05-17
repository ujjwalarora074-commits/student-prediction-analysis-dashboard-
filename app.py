from flask import Flask, request, redirect, session, jsonify, send_from_directory
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.utils
import json
import os
import io

app = Flask(__name__, static_folder='templates', static_url_path='')
app.secret_key = 'edu_predict_2026_secret'

@app.after_request
def add_header(response):
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, post-check=0, pre-check=0, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '-1'
    return response

BASE = os.path.dirname(os.path.abspath(__file__))

# ─── Load ML assets once at startup ─────────────────────────────────────────
best_model = scaler = target_mapping = feature_importances = df = None

def load_assets():
    global best_model, scaler, target_mapping, feature_importances, df
    try:
        best_model          = joblib.load(os.path.join(BASE, 'best_model.pkl'))
        scaler              = joblib.load(os.path.join(BASE, 'scaler.pkl'))
        target_mapping      = joblib.load(os.path.join(BASE, 'target_mapping.pkl'))
        feature_importances = pd.read_csv(os.path.join(BASE, 'feature_importances.csv'))
        df                  = pd.read_csv(os.path.join(BASE, 'dataset.csv'))
        print("[OK] ML assets loaded.")
    except Exception as e:
        print(f"[WARN] {e}  — run model.py first.")

load_assets()

def safe_int(v, d):
    try: return max(0, int(float(v)))
    except: return d

# ─── Serve HTML pages ────────────────────────────────────────────────────────

@app.route('/')
def index():
    return send_from_directory('templates', 'login.html')

@app.route('/dashboard')
def dashboard_page():
    if not session.get('logged_in'):
        return redirect('/')
    return send_from_directory('templates', 'dashboard.html')

@app.route('/favicon.ico')
def favicon():
    return '', 204

# ─── Auth API ────────────────────────────────────────────────────────────────

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json(force=True, silent=True) or {}
    if data.get('username') == 'admin' and data.get('password') == 'admin123':
        session['logged_in'] = True
        return jsonify({'ok': True})
    return jsonify({'ok': False, 'error': 'Invalid credentials. Use admin / admin123'}), 401

@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.clear()
    return jsonify({'ok': True})

# ─── Charts API ──────────────────────────────────────────────────────────────

@app.route('/api/charts')
def api_charts():
    if not session.get('logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    if df is None:
        return jsonify({'error': 'Data not loaded'}), 500

    fig1 = px.scatter(df, x='Attendance', y='Final_Exam_Marks', color='Performance',
                      color_discrete_map={'Pass': '#00E676', 'Fail': '#FF1744'},
                      title='Attendance vs Final Exam Marks',
                      template='plotly_dark', opacity=0.7)
    fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                       margin=dict(l=20, r=20, t=50, b=20),
                       font=dict(family='Outfit', size=13),
                       legend=dict(bgcolor='rgba(0,0,0,0)'))

    top5 = feature_importances.head(5)
    fig2 = px.bar(top5, x='Importance', y='Feature', orientation='h',
                  color='Importance', color_continuous_scale='Tealgrn',
                  title='Top Feature Importances',
                  template='plotly_dark')
    fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                       yaxis={'categoryorder': 'total ascending'},
                       margin=dict(l=20, r=20, t=50, b=20),
                       coloraxis_showscale=False,
                       font=dict(family='Outfit', size=13))

    return jsonify({
        'chart1': json.loads(json.dumps(fig1, cls=plotly.utils.PlotlyJSONEncoder)),
        'chart2': json.loads(json.dumps(fig2, cls=plotly.utils.PlotlyJSONEncoder))
    })

# ─── Single Predict API ───────────────────────────────────────────────────────

@app.route('/api/predict', methods=['POST'])
def api_predict():
    if not session.get('logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json(force=True, silent=True) or {}

    gender            = data.get('gender', 'Male')
    attendance        = safe_int(data.get('attendance'), 75)
    study_hours       = safe_int(data.get('study_hours'), 20)
    internal_marks    = safe_int(data.get('internal_marks'), 15)
    assignment_scores = safe_int(data.get('assignment_scores'), 10)
    final_exam_marks  = safe_int(data.get('final_exam_marks'), 25)
    total_score       = internal_marks + assignment_scores + final_exam_marks

    result = confidence = None
    if best_model and scaler:
        gender_enc = 0 if gender == 'Female' else 1
        X = pd.DataFrame({
            'Gender': [gender_enc], 'Attendance': [attendance],
            'Study_Hours': [study_hours], 'Internal_Marks': [internal_marks],
            'Assignment_Scores': [assignment_scores], 'Final_Exam_Marks': [final_exam_marks]
        })
        X_scaled = scaler.transform(X)
        pred     = best_model.predict(X_scaled)[0]
        result   = target_mapping.get(int(pred), str(pred))
        if hasattr(best_model, 'predict_proba'):
            probs      = best_model.predict_proba(X_scaled)[0]
            confidence = f"{float(np.max(probs)) * 100:.1f}%"

    suggestions = []
    if attendance < 75:
        suggestions.append("📉 Attendance Deficit: Below 75% — must be urgently improved to maintain curriculum continuity.")
    if study_hours < 20:
        suggestions.append("📚 Study Hours Low: Under 20 hrs/week. Introduce structured daily study schedules.")
    if internal_marks < 15:
        suggestions.append("📝 Internal Marks Concern: Below 15/30 limits the safety buffer going into final exams.")
    if not suggestions:
        suggestions.append("✅ All Key Metrics Healthy: Student is on track — maintain current habits.")

    return jsonify({
        'result': result, 'confidence': confidence,
        'total_score': total_score, 'suggestions': suggestions
    })

# ─── Bulk Predict API ─────────────────────────────────────────────────────────

REQUIRED_COLS = {'Gender', 'Attendance', 'Study_Hours',
                 'Internal_Marks', 'Assignment_Scores', 'Final_Exam_Marks'}

@app.route('/api/bulk_predict', methods=['POST'])
def api_bulk_predict():
    if not session.get('logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401

    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded.'}), 400

    file = request.files['file']
    if not file.filename.endswith('.csv'):
        return jsonify({'error': 'Only CSV files are accepted.'}), 400

    try:
        upload_df = pd.read_csv(file)
    except Exception as e:
        return jsonify({'error': f'Could not parse CSV: {str(e)}'}), 400

    # Validate required columns
    missing_cols = REQUIRED_COLS - set(upload_df.columns)
    if missing_cols:
        return jsonify({
            'error': f'CSV is missing required columns: {", ".join(sorted(missing_cols))}'
        }), 400

    try:
        # Handle missing values
        for col in ['Study_Hours', 'Attendance', 'Internal_Marks',
                    'Assignment_Scores', 'Final_Exam_Marks']:
            if col in upload_df.columns:
                upload_df[col] = pd.to_numeric(upload_df[col], errors='coerce')
                med = upload_df[col].median()
                if pd.isna(med):
                    med = 0
                upload_df[col] = upload_df[col].fillna(med)

        # Encode Gender
        upload_df['Gender_enc'] = upload_df['Gender'].apply(
            lambda g: 0 if str(g).strip().lower() == 'female' else 1
        )

        feature_cols = ['Gender_enc', 'Attendance', 'Study_Hours',
                        'Internal_Marks', 'Assignment_Scores', 'Final_Exam_Marks']

        X = upload_df[feature_cols].rename(columns={'Gender_enc': 'Gender'})

        if not (best_model and scaler):
            return jsonify({'error': 'ML model not loaded. Run model.py first.'}), 500

        X_scaled  = scaler.transform(X)
        preds     = best_model.predict(X_scaled)
        pred_labels = [target_mapping.get(int(p), str(p)) for p in preds]

        confidences = []
        if hasattr(best_model, 'predict_proba'):
            probs = best_model.predict_proba(X_scaled)
            confidences = [f"{float(np.max(p)) * 100:.1f}%" for p in probs]
        else:
            confidences = ['N/A'] * len(pred_labels)

        # Build result rows
        rows = []
        for i, (_, row) in enumerate(upload_df.iterrows()):
            student_id  = str(row.get('Student_ID', i + 1))
            gender_val  = str(row.get('Gender', '—'))
            attendance  = int(row.get('Attendance', 0))
            study_hours = int(row.get('Study_Hours', 0))
            internal    = int(row.get('Internal_Marks', 0))
            assignment  = int(row.get('Assignment_Scores', 0))
            final_exam  = int(row.get('Final_Exam_Marks', 0))
            total       = internal + assignment + final_exam
            result      = pred_labels[i]
            conf        = confidences[i]

            # Quick suggestion flag
            flags = []
            if attendance < 75:  flags.append('Low Attendance')
            if study_hours < 20: flags.append('Low Study Hours')
            if internal < 15:    flags.append('Low Internal Marks')

            rows.append({
                'student_id':       student_id,
                'gender':           gender_val,
                'attendance':       attendance,
                'study_hours':      study_hours,
                'internal_marks':   internal,
                'assignment_scores':assignment,
                'final_exam_marks': final_exam,
                'total_score':      total,
                'result':           result,
                'confidence':       conf,
                'flags':            ', '.join(flags) if flags else '✅ All Good'
            })

        total_students = len(rows)
        pass_count     = sum(1 for r in rows if r['result'] == 'Pass')
        fail_count     = total_students - pass_count
        pass_rate      = f"{(pass_count / total_students * 100):.1f}%" if total_students else "0%"
        avg_score      = f"{np.mean([r['total_score'] for r in rows]):.1f}"

        # Build bulk pass/fail pie chart
        pie_fig = px.pie(
            values=[pass_count, fail_count],
            names=['Pass', 'Fail'],
            color_discrete_sequence=['#00E676', '#FF1744'],
            title='Pass / Fail Distribution',
            template='plotly_dark',
            hole=0.45
        )
        pie_fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=50, b=20),
            font=dict(family='Outfit', size=13),
            legend=dict(bgcolor='rgba(0,0,0,0)')
        )
        pie_json = json.loads(json.dumps(pie_fig, cls=plotly.utils.PlotlyJSONEncoder))

        # Score distribution histogram
        hist_fig = px.histogram(
            x=[r['total_score'] for r in rows],
            nbins=20,
            color_discrete_sequence=['#3a7bd5'],
            title='Score Distribution (out of 100)',
            template='plotly_dark',
            labels={'x': 'Total Score', 'y': 'Count'}
        )
        hist_fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=50, b=20),
            font=dict(family='Outfit', size=13),
            showlegend=False
        )
        hist_json = json.loads(json.dumps(hist_fig, cls=plotly.utils.PlotlyJSONEncoder))

        return jsonify({
            'summary': {
                'total':     total_students,
                'pass':      pass_count,
                'fail':      fail_count,
                'pass_rate': pass_rate,
                'avg_score': avg_score
            },
            'rows':     rows,
            'pie_chart':  pie_json,
            'hist_chart': hist_json
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Server Error during bulk processing: {str(e)}'}), 500

# ─── Entry ───────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print("\n" + "="*52)
    print("  EduPredict — http://127.0.0.1:5000")
    print("  Login: admin / admin123")
    print("="*52 + "\n")
    app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False)
