## Learning Resource Popularity Study

Schools don't know which learning resources actually help students. This project uses the Open University Learning Analytics Dataset (OULAD) to compare how popular each learning material is with how much it actually helps, and shows why the two are different.

## Main finding: 
popularity says almost nothing about impact. Without adjustment, 120 of 168 materials looked helpful. After accounting for each student's prior ability and overall activity, the average effect was 0.02 points, and popularity and impact were barely related (correlation 0.07).

## Submission links
1. Notebook (HTML export):  [analysis.html](https://zahrawambai17-blip.github.io/learning-resource-popularity-study/analysis.html)
   - **Source notebook (IPYNB)**: [analysis.ipynb](https://github.com/zahrawambai17-blip/learning-resource-popularity-study/blob/main/analysis.ipynb)
2. Presentation (PDF): [Learning_Resource_Popularity_Study_Slides.pdf](https://github.com/zahrawambai17-blip/learning-resource-popularity-study/raw/main/Learning_Resource_Popularity_Study_Slides.pdf)
3. Demo video:  [demo video](https://youtu.be/BVIkhQC6LtY?si=ZGg6Pk-w0E8pkGeQ)
   
## What I built
1. Data preparation: filters the full OULAD to module AAA (748 students, two presentations).
2. Cleaning: every decision is logged in the notebook (missing values, banked scores, duplicate clicks).
3. Usage trends and cohort comparisons: weekly clicks, activity types, age band, deprivation band, presentation.
4. Popularity vs. learning impact: adjusted comparison of 168 materials with bootstrap uncertainty and a shuffle test.
5. Teacher report: sorts materials into REVIEW, KEEP, MONITOR and NO EVIDENCE.
6. Rule-based material tagger (optional AI feature): tags materials by content kind, course block and relative audience level, with a fallback.

## Key results

| Check                                      | Result                                      |
|--------------------------------------------|---------------------------------------------|
| Materials analysed                         | 168 (those with at least 30 uses)           |
| Looked helpful without adjustment          | 120 of 168 (average +3.0 points)            |
| Average effect after adjustment            | 0.02 points (5 positive, 8 negative)        |
| Correlation of popularity and impact       | 0.07                                        |
| "Significant" materials: real vs. shuffled | 13 vs. about 13 (range 5 to 25)             |
| Tagger block agreement, split halves       | 98%                                         |
| Tagger level agreement, split halves       | 54% (chance is 33%)                         |

The shuffle test matters: random data produces about as many "significant" materials as the real data, so individual results are leads for human review, not conclusions.

## Project structure

```text
README.md                  this file
analysis.ipynb             the full analysis (run top to bottom)
analysis.html              HTML export of the notebook
prepare_subset.py          filters raw OULAD to module AAA
test_data_quality.py       automated checks
requirements.txt           Python packages
data/                      cleaned data and outputs
  clean_students.csv, clean_assessments.csv, clean_clicks.csv
  student_engagement.csv, material_impact.csv
  teacher_report.csv, material_tags.csv

  ```
## How to reproduce
1. Install Python 3.9 or newer, then create and activate a virtual environment:
           -python -m venv venv
           -venv\Scripts\activate        (Windows)
2. Install packages: pip install -r requirements.txt
3. Download OULAD (see Data source below), unzip it into a folder named oulad_raw/ next to this README.
4. Run python prepare_subset.py. This creates the data/ folder with module AAA only.
5. Run jupyter notebook, open analysis.ipynb, and choose Kernel > Restart & Run All.
6. Run the tests: python -m pytest -v (expect 7 passed). Run the notebook first, because the tests check its output files.

The full raw data (about 450 MB) is not in this repository.

## Data source

Kuzilek, J., Hlosta, M., & Zdrahal, Z. (2017). Open University Learning Analytics dataset. Scientific Data, 4:170171. Licence: CC BY 4.0.

Official page: https://analyse.kmi.open.ac.uk/open-dataset
UCI mirror: https://archive.ics.uci.edu/ml/datasets/Open+University+Learning+Analytics+Dataset

The data is anonymised. No personal learner data and no API keys are used in this project.

## AI implementation: rule-based material tagger

OULAD materials have no titles, so keyword matching on titles isn't possible. The tagger uses three rules:

1. Content kind: looked up in an approved content index (activity type to kind, e.g. oucontent to "Core course content").
2. Topic block: the course block (between assessment deadlines) where most of the material's clicks happen. Needs at least 40% of clicks in one block.
Relative audience level: Support, Core or Stretch, from the average first assessment score of its users, compared only with materials in the same block.

3. Fallback: if a material has fewer than 30 users, or its use is spread across the course, the tag is UNTAGGED with the reason. A material not in the index returns a clear "not in the approved content index" message.

Sample output:
```text
Material 546678 (2013J)
  Content kind (index): Core course content
  Topic/block: Block 3 (to TMA3)  [rule: 78% of clicks in this block]
  Relative audience level: Stretch
  Popularity: 52% of students

FALLBACK: not in the approved content index (unknown material or excluded type).
```

Testing: students were split randomly in half and the materials tagged separately on each half. Block tags agreed on 98% of materials. Level tags agreed on 54% (chance is 33%), so the level is only an indicative signal.

What I verified myself: the first version made early materials look "Support" and late ones "Stretch". That was survivorship bias (weaker students drop out), so levels are now compared only within the same block. Only about 186 of roughly 390 materials had enough users to get a block tag.

## Limitations
1. Observational data: the results show association, not cause.
2. One module (AAA) and two presentations, from a UK distance-learning university, not a school.
3. Materials have no titles, so a flagged material can't be named.
4. The same student appears in several assessment windows, so the intervals are slightly optimistic.
5. 168 materials are tested at once, so some false positives are expected (the shuffle test shows this).

## AI-use reflection

How I used AI: I used Claude as a development and learning assistant. It suggested the OULAD dataset, helped plan the project, generated initial versions of some Python code, and explained the analytical methods. I reviewed the generated code and made changes where necessary rather than accepting every suggestion as final.

My contributions: I independently downloaded and inspected the dataset, identified that it lacked pre-existing material tags, and developed the code for the tagging system and teachers' report. I also decided how the tagger would classify and interpret its outputs, selected the project scope (module AAA), and wrote the Markdown explanations throughout the notebook.

Verification and evaluation: I set up and ran the project locally, troubleshot implementation issues, and passed all seven automated tests. I checked the data-cleaning steps, evaluated the shuffle-test results, and identified limitations in the tagger's classification. I also documented the findings and published the project on GitHub.

AI assisted with the initial implementation, but I made the key project decisions, extended its functionality, reviewed the code, validated the results, and took responsibility for the final analysis.
