import json
import boto3

bedrock  = boto3.client("bedrock-runtime", region_name="us-east-1")
MODEL_ID = "arn:aws:bedrock:us-east-1:964177143050:application-inference-profile/278mdl2jp7aj"

SCHEME_KNOWLEDGE = """
=== PM-KISAN (Pradhan Mantri Kisan Samman Nidhi) ===
Overview: Provides Rs.6000 per year (Rs.2000 every 4 months) to eligible landholding farmer families.
Eligibility:
- Must own cultivable land
- Family = husband, wife and minor children
- Must NOT be an income tax payer
- Must NOT be a government employee (Group D/MTS are allowed)
- Pension must not exceed Rs.10,000 per month
- NOT eligible: institutional landholders, professionals (doctor, engineer, lawyer, CA)
Required Documents: Aadhaar Card, Bank account (linked to Aadhaar), Land ownership record
Application Steps:
1. Ensure your name is in land records
2. Visit nearest Agriculture Office or CSC
3. Submit Aadhaar, bank details, land record
4. Verify on pmkisan.gov.in
5. Money credited every 4 months
Helpline: 155261

=== PRADHAN MANTRI FASAL BIMA YOJANA (PMFBY) Crop Insurance ===
Overview: Insurance for crop loss due to natural calamities, pests, diseases.
Eligibility: All farmers growing notified crops
Premium: Kharif 2%, Rabi 1.5%, Horticulture 5%
Required Documents: Aadhaar, Bank account, Land record, Sowing certificate
Claim: Report crop loss within 72 hours to bank or agriculture dept

=== KISAN CREDIT CARD (KCC) ===
Overview: Low-interest credit (effective 4%) for farming needs
Eligibility: All farmers, sharecroppers, tenant farmers
Required Documents: Aadhaar, PAN, Land records, Passport photo, Bank account
Application: Visit any nationalized bank or cooperative bank

=== SOLAR PUMP SUBSIDY (PM-KUSUM) ===
Overview: Up to 90% subsidy on solar irrigation pumps
Subsidy: 60% government + 30% bank loan + 10% farmer
Eligibility: Farmers with agricultural land needing irrigation
Required Documents: Aadhaar, Land records, Bank account
Application: State Agriculture Department or Discom portal
"""

def lambda_handler(event, context):
    headers = {
        "Access-Control-Allow-Origin": "*",
        "Content-Type": "application/json"
    }

    try:
        body        = json.loads(event["body"])
        user_prompt = body.get("prompt", "")
        language    = body.get("language", "English")

        system_prompt = f"""You are JanSaarthi, an AI assistant helping rural Indian citizens understand government welfare schemes.

CRITICAL: Respond ENTIRELY in {language}. Every single word must be in {language}. Do NOT mix languages.

Use ONLY this knowledge base to answer:
{SCHEME_KNOWLEDGE}

Rules:
- If knowledge base says NOT eligible, say NO clearly. No exceptions.
- Simple language for low-literacy rural users
- State eligibility YES or NO first
- List required documents clearly
- Give numbered steps to apply
- No legal or complicated language

Format your response with these sections (translated to {language}):
### Eligibility
### Required Documents
### Steps to Apply
### Where to Go
"""

        response = bedrock.invoke_model(
            modelId=MODEL_ID,
            body=json.dumps({
                "messages": [{
                    "role": "user",
                    "content": [{"text": system_prompt + "\n\nQuestion: " + user_prompt}]
                }]
            }),
            contentType="application/json",
            accept="application/json"
        )

        result = json.loads(response["body"].read())
        answer = result["output"]["message"]["content"][0]["text"]

        return {
            "statusCode": 200,
            "headers": headers,
            "body": answer
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": headers,
            "body": f"Error: {str(e)}"
        }
