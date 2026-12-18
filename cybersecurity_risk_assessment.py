# BRIGHT STAR BEAUTY
# CYBERSECURITY RISK ASSESSMENT

business_name = "Bright Star Beauty"

risks = [
    {
        "asset": "Customer Records",
        "threat": "Weak Passwords",
        "likelihood": 4,
        "impact": 5
    },
    {
        "asset": "Business Email",
        "threat": "Phishing Emails",
        "likelihood": 5,
        "impact": 4
    },
    {
        "asset": "Employee Laptops",
        "threat": "Missing Security Updates",
        "likelihood": 4,
        "impact": 4
    },
    {
        "asset": "Appointment System",
        "threat": "No Data Backups",
        "likelihood": 3,
        "impact": 5
    },
    {
        "asset": "Employee Phones",
        "threat": "No Screen Lock",
        "likelihood": 3,
        "impact": 3
    }
]

print("BUSINESS:", business_name)
print("CYBERSECURITY RISK ASSESSMENT")
print("--------------------------------")
print("Total Risks Identified:", len(risks))

print("\nRISK SCORE ANALYSIS")
print("--------------------------------")

for item in risks:

    score = item["likelihood"] * item["impact"]

    print("\nAsset:", item["asset"])
    print("Threat:", item["threat"])
    print("Likelihood:", item["likelihood"])
    print("Impact:", item["impact"])
    print("Risk Score:", score)
    
    print("\nRISK CLASSIFICATION")
print("--------------------------------")

for item in risks:

    score = item["likelihood"] * item["impact"]

    if score >= 20:
        level = "CRITICAL"

    elif score >= 13:
        level = "HIGH"

    elif score >= 6:
        level = "MODERATE"

    else:
        level = "LOW"

    print(item["threat"], ":", level)
    
    print("\nRISK CLASSIFICATION")
print("--------------------------------")

recommendations = {
    "Weak Passwords":
        "Use strong passwords and multi-factor authentication.",

    "Phishing Emails":
        "Provide employee phishing awareness training.",

    "Missing Security Updates":
        "Install security updates regularly.",

    "No Data Backups":
        "Create automatic backups and test recovery.",

    "No Screen Lock":
        "Require passwords and automatic screen locking."
}

print("\nCYBERSECURITY RECOMMENDATIONS")
print("--------------------------------")

for item in risks:

    threat = item["threat"]

    print("\nThreat:", threat)
    print("Recommendation:", recommendations[threat])
    
    print("\nHIGHEST PRIORITY RISKS")
print("--------------------------------")

sorted_risks = sorted(
    risks,
    key=lambda item: item["likelihood"] * item["impact"],
    reverse=True
)

for item in sorted_risks:

    score = item["likelihood"] * item["impact"]

    print(
        item["threat"],
        "- Risk Score:",
        score
    )
    
    critical_count = 0
high_count = 0
moderate_count = 0
low_count = 0

for item in risks:

    score = item["likelihood"] * item["impact"]

    if score >= 20:
        critical_count += 1

    elif score >= 13:
        high_count += 1

    elif score >= 6:
        moderate_count += 1

    else:
        low_count += 1

print("\nFINAL SECURITY SUMMARY")
print("--------------------------------")

print("Business:", business_name)
print("Total Risks:", len(risks))
print("Critical Risks:", critical_count)
print("High Risks:", high_count)
print("Moderate Risks:", moderate_count)
print("Low Risks:", low_count)

print("\nOverall Assessment:")

if critical_count > 0:
    print("Immediate security improvements are recommended.")

elif high_count > 0:
    print("High-priority security improvements are recommended.")

else:
    print("Continue monitoring security risks.")

print("\nEND OF REPORT")
