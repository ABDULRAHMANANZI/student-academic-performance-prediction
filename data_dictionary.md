# Data Dictionary

Source file: `xAPI-Edu-Data.csv` (provided by the project owner).

| Column | Data type in CSV | Unique values | Role | Description based on column name and observed values |
|---|---:|---:|---|---|
| `gender` | object | 2 | Input feature | Student gender (categorical). |
| `NationalITy` | object | 14 | Input feature | Student nationality (categorical). |
| `PlaceofBirth` | object | 14 | Input feature | Student place of birth (categorical). |
| `StageID` | object | 3 | Input feature | Educational stage (categorical). |
| `GradeID` | object | 10 | Input feature | Grade identifier (categorical). |
| `SectionID` | object | 3 | Input feature | Class section identifier (categorical). |
| `Topic` | object | 12 | Input feature | Course/subject topic (categorical). |
| `Semester` | object | 2 | Input feature | Semester identifier (categorical). |
| `Relation` | object | 2 | Input feature | Relationship of the responding parent/guardian (categorical). |
| `raisedhands` | int64 | 82 | Input feature | Count/level of student hand-raising activity (integer). |
| `VisITedResources` | int64 | 89 | Input feature | Count/level of visits to learning resources (integer). |
| `AnnouncementsView` | int64 | 88 | Input feature | Count/level of viewed announcements (integer). |
| `Discussion` | int64 | 90 | Input feature | Count/level of discussion participation (integer). |
| `ParentAnsweringSurvey` | object | 2 | Input feature | Whether a parent answered the survey (categorical). |
| `ParentschoolSatisfaction` | object | 2 | Input feature | Parent satisfaction with the school (categorical). |
| `StudentAbsenceDays` | object | 2 | Input feature | Absence category: Under-7 or Above-7 (categorical). |
| `Class` | object | 3 | Target | Target label: Low (L), Middle (M), High (H). |

**Note:** Descriptions are operational interpretations of the column names and observed values; confirm definitions against the dataset documentation before final submission.
