# phtrs_summary.py

actors = {
    "Citizen": [
        "Report Pothole",
        "Track Report Status",
        "Submit Damage Claim"
    ],

    "Public Works Admin": [
        "View Pothole Reports",
        "Assign Repair Crew",
        "Create Work Order",
        "Update Work Order",
        "Generate Reports"
    ],

    "Repair Crew": [
        "View Assigned Work Orders",
        "Update Repair Status",
        "Record Hours Worked",
        "Record Materials Used"
    ]
}

print("PHTRS UML USE CASE SUMMARY")
print("=" * 40)

for actor, use_cases in actors.items():

    print(f"\nActor: {actor}")

    for use_case in use_cases:
        print(f"  - {use_case}")

print("\n")
print("=" * 40)
print("SYSTEM SUMMARY")
print("=" * 40)

print("""
The Pothole Tracking and Repair System (PHTRS)
allows citizens to report potholes and submit
damage claims online.

Public Works Administrators manage reported
potholes, create work orders, assign repair
crews, and generate reports.

Repair crews update repair status, labor
hours, and materials used through a mobile
interface.
""")