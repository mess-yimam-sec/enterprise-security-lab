def count_access_denied(events):
    count = 0
    for event in events:
        if event.get("ErrorCode") == "AccessDenied":
            count += 1
    return count


event1 = [
    {"EventName": "CreateUser", "ErrorCode": None},
    {"EventName": "StopInstances", "ErrorCode": "AccessDenied"},
    {"EventName": "DescribeInstances", "ErrorCode": None}
]

result = count_access_denied(event1)
print("Total AccessDenied events:", result)