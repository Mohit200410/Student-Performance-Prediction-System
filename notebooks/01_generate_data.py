import pandas as pd
import numpy as np

np.random.seed(42)

n = 2000

df = pd.DataFrame({
    "attendance_pct": np.random.randint(40, 100, n),
    "quiz_avg": np.random.randint(20, 100, n),
    "assign_avg": np.random.randint(30, 100, n),
    "study_hours": np.random.randint(1, 20, n),
    "midterm_score": np.random.randint(20, 100, n),
})

# Rule-based label (simulation logic)
df["passed"] = (
    (df["attendance_pct"] > 65) &
    (df["quiz_avg"] > 50) &
    (df["assign_avg"] > 50) &
    (df["study_hours"] > 5)
).astype(int)

df.to_csv("data/students.csv", index=False)

print("Dataset created successfully!")