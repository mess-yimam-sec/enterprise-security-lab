import boto3

cloudtrail = boto3.client("cloudtrail", region_name="us-east-1")
response = cloudtrail.lookup_events(MaxResults=3)
events = response.get("Events", [])
count = 0

print(f"{'AWS Action':<35} {'Event Time':<28} {'Username':<20}")
print("-" * 85)
for event in events:
    action = event.get("EventName")
    event_time = event.get("EventTime")
    username = event.get("Username")
    print(f"{action:<35} {str(event_time):<28} {username:<20}")
    if username is None:
        username = "not available"
count+=1
#print("AWS Action is:", event.get("EventName"))
#print("Event time is:", event.get("EventTime"))
    #print(f"{action:<35} {str(event_time):<28} {username:<20}")
    #else:
       # print("username", event.get("Username"))
print("-"*85)
print("The total number of non owner", count)

