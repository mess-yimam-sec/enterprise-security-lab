from store_result import detect_sensetive_event, events

def classify_severity(action):
    
    high_severity = {"DeleteTrail", "StopLogging"}      
    if action in high_severity:
        severity = "High"
    elif action == "CreateAccessKey" :
        severity = "Medium"
    else :
        severity = "Unclassified"
    return severity
"""print(classify_severity("DeleteTrail"))
print(classify_severity("StopLogging"))
print(classify_severity("CreateAccessKey"))
print(classify_severity("Unclassified"))"""
total, security_detection = detect_sensetive_event(events)
for event in security_detection:
    event1 = event.get("EventName")
    severity = classify_severity(event1)
    event["Severity"] = severity
print("Enriched security findings:", security_detection)
print("toral detected events:", total)


    