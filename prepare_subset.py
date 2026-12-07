
import pandas as pd
from pathlib import Path

RAW = Path("oulad_raw")
OUT = Path("data")
OUT.mkdir(exist_ok=True)
MODULE = "AAA"  # change to e.g. "GGG" to try another module

def only_module(df):
    return df[df["code_module"] == MODULE]

courses = only_module(pd.read_csv(RAW / "courses.csv"))
assessments = only_module(pd.read_csv(RAW / "assessments.csv"))
vle = only_module(pd.read_csv(RAW / "vle.csv"))
students = only_module(pd.read_csv(RAW / "studentInfo.csv"))
registration = only_module(pd.read_csv(RAW / "studentRegistration.csv"))

# studentAssessment has no module column: filter through assessment ids
student_assessment = pd.read_csv(RAW / "studentAssessment.csv")
student_assessment = student_assessment[
    student_assessment["id_assessment"].isin(assessments["id_assessment"])
]

# studentVle is huge (~450 MB): read in chunks and keep only this module
chunks = pd.read_csv(RAW / "studentVle.csv", chunksize=1_000_000)
student_vle = pd.concat(only_module(c) for c in chunks)

for name, df in {
    "courses": courses, "assessments": assessments, "vle": vle,
    "studentInfo": students, "studentRegistration": registration,
    "studentAssessment": student_assessment, "studentVle": student_vle,
}.items():
    df.to_csv(OUT / f"{name}.csv", index=False)
    print(f"{name:20s} {len(df):>9,} rows")
