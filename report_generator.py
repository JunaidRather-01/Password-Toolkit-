from datetime import datetime


def generate_report(results):
    with open("audit_report.txt", "w") as f:
        f.write("PASSWORD SECURITY AUDIT REPORT\n")
        f.write("Generated on: " + str(datetime.now()) + "\n\n")
        f.write(results)

    print("[+] Report generated: audit_report.txt")