import json

def merge_working_hours(employee_ids, working_hours):
    result = []
    for employee_id, working_hour in zip(employee_ids, working_hours):
        if(working_hour >= 0):
            result.append({"employee_id": employee_id, "working_hour": working_hour})
    return result

employee_ids = ["E001", "E002", "E003"]
working_hours = [8, 6.5, 7]
print(
    json.dumps(
        merge_working_hours(
            employee_ids, working_hours
            ), 
            indent=4
        )
    )