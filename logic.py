import csv
from datetime import datetime, timedelta, date
from array import array

def clean_learners_csv(path):
    cleaned = []
    accepted = 0
    rejected = 0

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for line_number, row in enumerate(reader, start=2): 
            try:
        
                row = {k: (v.strip() if v is not None else "") for k, v in row.items()}

                
                required = ["learner_id", "name", "programme", "quiz_mark",
                            "learner_type", "date_registered_on"]
                for field in required:
                    if not row[field]:
                        raise ValueError(f"Missing required field: {field}")

                
                try:
                    row["quiz_mark"] = float(row["quiz_mark"])
                except ValueError:
                    raise ValueError(f"Invalid quiz_mark: {row['quiz_mark']}")

                
                try:
                    row["date_registered_on"] = datetime.strptime(row["date_registered_on"], "%Y-%m-%d")
                except ValueError:
                    raise ValueError(f"Invalid date format: {row['date_registered_on']}")

        
                row["name"] = " ".join(row["name"].split())
                row["programme"] = row["programme"].title()
                row["learner_type"] = row["learner_type"].title()

                cleaned.append(row)
                accepted += 1

            except Exception as e:
                print(f"Skipping row {line_number}: {e}")
                rejected += 1

    return cleaned, accepted, rejected

APP_SETTINGS = (
    "max_rows=100",
    "version=1.0"
)


accepted_rows = []         
programmes = set()          
learners = {}               
int_values = array('i')     

incoming_rows = [
    {"learner_id": 101, "name": "Amina  Nkosi", "programme": "Python", "quiz_mark": 82, "date_registered_on": 2026-10-01 },
    {"learner_id": 102, "name": "Benjamin van Wy", "programme": "Data", "quiz_mark": 57, "date_registered_on": 2026-10-03 },
    {"learner_id": 103, "name": "Carla Molefe", "programme": "Python", "quiz_mark": 60, "date_registered_on": 2026-10-05 },
    {"learner_id": 104, "name": "Dineo Sibiya", "programme": "Cloud", "quiz_mark": "not_a_mark", "date_registered_on": 2026-10-07 },
]

for row in incoming_rows:
    learner_id = row["learner_id"]
    programme = row["programme"]
    quiz_mark = row["quiz_mark"]

    programmes.add(programme)

    if isinstance(quiz_mark , int):
        int_values.append(quiz_mark )

    if learner_id not in learners:
        learners[learner_id] = {
            "learner_id": learner_id,
            "name": row["name"],
            "rows": []
        }

    learners[learner_id]["rows"].append(row)
    accepted_rows.append(row)

sorted_rows = sorted(accepted_rows, key=lambda r: r["quiz_mark"], reverse=True)

search_results = [r for r in accepted_rows if r["learner_id"] == 101]

print("Application Settings:", APP_SETTINGS)
print("Distinct programmes:", programmes)
print("Total Integer Values:", len(int_values), "->", list(int_values))
print("Sorted Rows (by quiz_mark ):" )
for r in sorted_rows:
    print(r)

print("Search Results (learner_id=101):")
for r in search_results:
    print(r)

print("Learner Dictionary:")
for lid, data in learners.items():
    print(lid, "->", data)

def validate_record(record):
    """
    Validates and normalises a learner record.
    Required fields: name, programme, learner_type, quiz_mark, date_registered_on .
    Returns (True, normalized_record) or (False, error_message).
    """
    required = ["name", "programme", "learner_type", "quiz_mark", "date_registered_on"]

    for field in required:
        if field not in record or record[field] in (None, ""):
            return False, f"Missing or empty field: {field}"

    lt = record["learner_type"].strip().title()
    if lt not in ("Standard", "Funded"):
        return False, f"Invalid learner type: {record['learner_type']}"

    try:
        mark = float(record["quiz_mark"])
    except ValueError:
        return False, f"Invalid mark: {record['quiz_mark']}"

    try:
        date_registered_on = date.fromisoformat(record["date_registered_on"])
    except ValueError:
        return False, f"Invalid registration date: {record['date_registered_on']}"

    normalized = {
        "name": record["name"].strip(),
        "programme": record["programme"].strip(),
        "learner_type": lt,
        "quiz_mark": quiz_mark,
        "date_registered_on": date_registered_on
    }
    return True, normalized


def calculate_outcome(record):
    """
    Applies business rules:
    - PASS if mark >= 60 else AT RISK
    - Standard fee = 500, Funded fee = 250
    - Follow-up date = reg_date + 14 days
    """
    status = "PASS" if record["quiz_mark"] >= 60 else "AT RISK"
    fee = 500.00 if record["learner_type"] == "Standard" else 250.00
    follow_up = record["date_registered_on"] + timedelta(days=14)

    return {
        "status": status,
        "fee": fee,
        "follow_up": follow_up
    }


records = [
    {"name": "Amina Nkosi", "programme": "Python", "learner_type": "Standard", "quiz_mark": 82, "date_registered_on": "2026-11-01"},
    {"name": "Benjamin van Wy", "programme": "Data", "learner_type": "Funded", "quiz_mark": 57, "date_registered_on": "2026-11-03"},
    {"name": "Carla Molefe", "programme": "Python", "learner_type": "Funded", "quiz_mark": 60, "date_registered_on": "2026-11-05"}, 
    {"name": "Dineo Sibiya", "programme": "Cloud", "learner_type": "Standard", "quiz_mark": "not-a-mark", "date_registered_on": "2026-11-07"}
]

valid_records = []
rejected_records = []
pass_count = 0
risk_count = 0
total_fees = 0.0
programmes = set()

for rec in records:
    is_valid, result = validate_record(rec)

    if not is_valid:
        rejected_records.append((rec, result))
        continue

    outcome = calculate_outcome(result)
    result.update(outcome)

    valid_records.append(result)
    programmes.add(result["programme"])
    total_fees += outcome["fee"]

    if outcome["status"] == "PASS":
        pass_count += 1
    else:
        risk_count += 1

print("VALID RECORDS")
for r in valid_records:
    print(f"{r['name']} | {r['programme']} | {r['learner_type']} | {r['status']} | "
          f"Fee: R{r['fee']:.2f} | Follow-up: {r['follow_up']}")

print(" REJECTED RECORDS")
for r, msg in rejected_records:
    print(f"{r} → {msg}")

print("SUMMARY")
print(f"PASS learners: {pass_count}")
print(f"AT RISK learners: {risk_count}")
print(f"Distinct programmes: {len(programmes)} → {programmes}")
print(f"Total fees (accepted learners): R{total_fees:.2f}")

class Learner:
    def __init__(self, name, quiz_mark):
        self.__quiz_mark = None
        self.name = name
        self.quiz_mark = quiz_mark

    @property
    def quiz_mark(self):
        return self.__quiz_mark

    @quiz_mark.setter
    def quiz_mark(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Mark must be a number.")
        if value < 0 or value > 100:
            raise ValueError("Mark must be between 0 and 100.")
        self.__quiz_mark = value

    def calculate_fee(self, base_fee):
        if self.quiz_mark >= 60:
            return base_fee * 0.8
        else:
            return base_fee


class FundedLearner(Learner):
    def calculate_fee(self, base_fee):
        return base_fee * 0.5

learners = [
    Learner("Amina Nkosi", 82),
    FundedLearner("Bennjamin", 57),
    FundedLearner("Carla Molefe", 70),
    Learner("Dineo Sibiya", 0)
]

base_fee = 1000

for person in learners:
    fee = person.calculate_fee(base_fee)
    print(f"{person.name} pays: {fee}")