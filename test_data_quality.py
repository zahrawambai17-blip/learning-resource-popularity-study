import pandas as pd
import pytest
from pathlib import Path

DATA = Path("data")


def load(name):
    path = DATA / name
    if not path.exists():
        pytest.skip(f"{name} not found - run the notebook first")
    return pd.read_csv(path)


def test_students_have_no_missing_deprivation_band():
    s = load("clean_students.csv")
    assert s["imd_band"].notna().all()
    assert "10-20" not in set(s["imd_band"])          

def test_students_are_unique_per_presentation():
    s = load("clean_students.csv")
    assert not s.duplicated(["id_student", "code_presentation"]).any()


def test_assessments_have_valid_scores_and_no_banked_rows():
    a = load("clean_assessments.csv")
    assert a["score"].notna().all()
    assert a["score"].between(0, 100).all()
    assert (a["is_banked"] == 0).all()


def test_clicks_are_unique_per_student_material_day():
    c = load("clean_clicks.csv")
    assert not c.duplicated(["code_presentation", "id_student", "id_site", "date"]).any()
    assert (c["sum_click"] > 0).all()
    assert c["activity_type"].notna().all()


def test_material_impact_intervals_are_ordered():
    m = load("material_impact.csv")
    assert (m["ci_low"] <= m["impact"]).all()
    assert (m["impact"] <= m["ci_high"]).all()
    assert m["popularity"].between(0, 1).all()


def test_teacher_report_uses_only_known_priorities():
    r = load("teacher_report.csv")
    assert set(r["priority"]) <= {"REVIEW", "KEEP", "MONITOR", "NO EVIDENCE"}
    assert r["advice"].notna().all()


def test_tagger_has_a_fallback_for_every_untagged_material():
    t = load("material_tags.csv")
    untagged = t["topic_tag"].str.startswith("UNTAGGED")
    assert (t.loc[untagged, "topic_source"] == "fallback").all()
    assert t["kind"].notna().all()
