import boto3
import csv
cloudtrail = boto3.client("cloudtrail", region_name="us-east-1")
response = cloudtrail.lookup_events(MaxResults=10)
events = response.get("Events", [])
def print_cloudtrail_report(events):
    count = 0

    print(f"{'AWS Action':<35} {'Event Time':<28} {'Username':<20}")
    print("-" * 85)
    with open("cloudtrail_report.csv", "w", newline="") as file:
         writer = csv.writer(file)
         writer.writerow(["EventName", "Event Time", "Username"])
         for event in events:
             action = event.get("EventName")
             event_time = event.get("EventTime")
             username = event.get("Username")
             if username is None:
                username = "Not available"
                count += 1
             writer.writerow([action, event_time, username])
             print(f"{action:<35} {str(event_time):<28} {username:<20}")
         
    print("-" * 85)
    return count    
def count_events(events):
    count = len(events)
    return count
    
if __name__ == "__main__":
    missing_count = print_cloudtrail_report(events)
    result = count_events(events)

    print("Missing usernames:", missing_count)
    print("Total events:", result)

    if result > 0:
        percentage = (missing_count/result)*100
    else:
        percentage = 0
    
    print(f"Missing username count returned: {percentage: .2f}%")
    print("Total events with missing usernames:", result)


