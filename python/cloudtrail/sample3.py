#import csv
events = [
    {"EventName": "DescribeVpcs", "Username": "admin"},
    {"EventName": "DeleteTrail", "Username": "security-user"},
    {"EventName": "ListBuckets", "Username": "developer"},
    {"EventName": "StopLogging", "Username": "admin"},
    {"EventName": "CreateAccessKey", "Username": "iam-user"},
    {"EventName": "DescribeInstances", "Username": "developer"}
]

def detect_sensetive_event(events):
    count = 0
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
    return count
        #else:
            #print("A match is not found")
            
result = detect_sensetive_event(events)
print("Total sensetive events", result)
