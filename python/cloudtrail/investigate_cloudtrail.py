import boto3

sts = boto3.client("sts", region_name="us-east-1")

identity = sts.get_caller_identity()

print("AWS Account:", identity["Account"])
print("AWS Identity:", identity["Arn"])

cloudtrail = boto3.client("cloudtrail", region_name="us-east-1")

print("CloudTrail client initialized successfully")

response = cloudtrail.lookup_events(MaxResults=3)

events = response.get("Events", [])

print("Events retrieved:", len(events))
print("First AWS event:", events[0].get("EventName"))
count = 0
for event in events:
    print("AWS Action:",event.get("EventName"))
    print("AWS Action:", event.get("EventTime"))
    if event.get("UserName") is None:
         print("Username: Not available")
         count+=1
        #print("The number of missing username is:" , count)
    else:
         print("Username:", event.get("Username"))
print("The number of missing username is:" , count)



      

