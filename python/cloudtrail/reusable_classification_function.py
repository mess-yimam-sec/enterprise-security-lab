
def classify_severity(action):

    high_severity = {"DeleteTrail", "StopLogging"}

    if action in high_severity:
        severity = "High"
    elif action == "CreateAccessKey":
        severity = "Medium"
    else:
        severity = "Unclassified"

    return severity


if __name__ == "__main__":
    print(classify_severity("DeleteTrail"))
    print(classify_severity("StopLogging"))
    print(classify_severity("CreateAccessKey"))
    print(classify_severity("DescribeVpcs"))
