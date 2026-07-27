"""
evaluate.py

A minimal evaluation harness. Compares model output against
hand-written expected answers for the fields that are easy to
check deterministically (category, booleans, counts).

Usage:
    python evaluate.py
"""

import json

# Hand-written expected answers for a subset of fields.
# Not every field is checked -- summary/hazards text is open-ended,
# so we only score the fields where exact/near-exact matching is fair.
EXPECTED = {
    "collision_001": {
        "incident_type": "vehicle_collision",
        "injuries_reported": True,
        "location_confirmed": False,
    },
    "fire_001": {
        "incident_type": "house_fire",
        "injuries_reported": False,
        "location_confirmed": False,
    },
    "missing_001": {
        "incident_type": "missing_person",
        "injuries_reported": False,
        "location_confirmed": False,
    },
    "welfare_001": {
        "incident_type": "welfare_check",
        "injuries_reported": False,
        "location_confirmed": False,
    },
}


def main():
    with open("results.json") as f:
        results = {r["id"]: r for r in json.load(f)}

    total_fields = 0
    correct_fields = 0
    report_rows = []

    for call_id, expected in EXPECTED.items():
        result = results.get(call_id)
        if not result or "error" in result:
            report_rows.append((call_id, "ERROR / MISSING", "-", "-"))
            continue

        extracted = result["extracted"]
        for field, expected_value in expected.items():
            actual_value = extracted.get(field)
            total_fields += 1
            is_correct = actual_value == expected_value
            correct_fields += int(is_correct)
            report_rows.append(
                (
                    call_id,
                    field,
                    f"expected={expected_value}",
                    f"got={actual_value}  {'OK' if is_correct else 'MISS'}",
                )
            )

    print("=" * 70)
    print("EVALUATION REPORT")
    print("=" * 70)
    for row in report_rows:
        print(f"{row[0]:<18} {row[1]:<20} {row[2]:<22} {row[3]}")

    print("-" * 70)
    if total_fields:
        accuracy = correct_fields / total_fields * 100
        print(f"Field accuracy: {correct_fields}/{total_fields} ({accuracy:.1f}%)")
    print("=" * 70)


if __name__ == "__main__":
    main()
