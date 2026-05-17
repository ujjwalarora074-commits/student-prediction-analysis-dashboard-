import pandas as pd
import numpy as np

def generate_student_data(num_samples=1000):
    np.random.seed(42)
    
    # 1. Generate core independent variables
    student_ids = [f"STU{str(i).zfill(4)}" for i in range(1, num_samples + 1)]
    genders = np.random.choice(['Male', 'Female'], p=[0.5, 0.5], size=num_samples)
    attendance = np.random.randint(50, 101, size=num_samples) # Attendance percentage (50-100)
    study_hours = np.random.randint(1, 41, size=num_samples)   # Weekly study hours (1-40)
    
    # 2. Add some realistic noise and correlation to calculate internal marks
    # Attendance and study hours positively affect internal marks (out of 30)
    internal_marks = (attendance * 0.15) + (study_hours * 0.25) + np.random.normal(0, 2, num_samples)
    internal_marks = np.clip(np.round(internal_marks), 0, 30)
    
    # Assignment scores (out of 20)
    assignment_scores = (study_hours * 0.3) + (attendance * 0.05) + np.random.normal(0, 1.5, num_samples)
    assignment_scores = np.clip(np.round(assignment_scores), 0, 20)
    
    # 3. Final exam marks (out of 50)
    # Total marks is 100. Let's make final exams strongly correlated with previous efforts.
    final_exam_marks = (study_hours * 0.6) + (attendance * 0.2) + (internal_marks * 0.5) + np.random.normal(0, 5, num_samples)
    final_exam_marks = np.clip(np.round(final_exam_marks), 0, 50)
    
    # Total marks calculate to decide grade/pass
    total_marks = internal_marks + assignment_scores + final_exam_marks
    
    # Target variable: Performance
    # Convert into binary: Pass (>= 40) or Fail (< 40)
    performance = ['Pass' if m >= 40 else 'Fail' for m in total_marks]
    
    # Create DataFrame
    df = pd.DataFrame({
        'Student_ID': student_ids,
        'Gender': genders,
        'Attendance': attendance,
        'Study_Hours': study_hours,
        'Internal_Marks': internal_marks,
        'Assignment_Scores': assignment_scores,
        'Final_Exam_Marks': final_exam_marks,
        'Performance': performance
    })
    
    # Add a little missing data intentionally for preprocessing exercise
    missing_indices = np.random.choice(df.index, size=int(num_samples * 0.05), replace=False)
    df.loc[missing_indices, 'Study_Hours'] = np.nan
    
    return df

if __name__ == "__main__":
    print("Generating synthetic student performance dataset...")
    df = generate_student_data(1000)
    df.to_csv("dataset.csv", index=False)
    print("dataset.csv created successfully.")
