
from store_result import detect_sensitive_event, events
from reusable_classification_function import classify_severity


def security_report(findings):

    count = 0

    print("AWS Security Investigation Report")
    print("." * 60)
    print("Findings received:", len(findings))
    enriched_findings = []
    for event in findings:
        event1 = event.get("EventName")
        u_name = event.get("Username")

        # Reuse the classification function
        severity = classify_severity(event1)

        # Store severity in the event dictionary
        enriched_event = event.copy()
        enriched_event["Severity"] = severity
        enriched_findings.append(enriched_event)

        print("The findings are:", event1, "|", u_name, "|", severity)

        count += 1

    return count, enriched_findings


if __name__ == "__main__":

    total, security_detection = detect_sensitive_event(events)
    reported_count, enriched_findings = security_report(security_detection)
    print("-" * 60)
    
    print("Total reported findings:", reported_count)
    print("Total sensitive events:", total)
    print("Original findings:", security_detection)
    print("Enriched findings:", enriched_findings)
