events = [
    {"EventName": "DescribeVpcs", "Username": "admin"},
    {"EventName": "DeleteTrail", "Username": "security-user"},
    {"EventName": "ListBuckets", "Username": "developer"},
    {"EventName": "StopLogging", "Username": "admin"},
    {"EventName": "CreateAccessKey", "Username": "iam-user"},
    {"EventName": "DescribeInstances", "Username": "developer"}
]

def detect_sensitive_event(events):
    count = 0
    findings = []
    target_action = {
                        "StopLogging",
                        "CreateAccessKey",
                        "DeleteTrail",
     }

    for event in events:
        
        action = event.get("EventName")
        u_name = event.get("Username")     
        if action in target_action: 
            print(action,"|", u_name)
            count += 1
            findings.append(event)
    return count, findings
if __name__ == "__main__":          
    total, security_detection = detect_sensitive_event(events)
    print("The number of events found is:", len(security_detection))
    print("Total sensetive events", total)
    print("detected_events", security_detection)


