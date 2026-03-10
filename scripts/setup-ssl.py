import subprocess
import json
import os
import time
import sys

# Configuration
DOMAIN = "thefullertonian.com"
SANs = ["www.thefullertonian.com"]
REGION = "us-east-1"
PROFILE = "mark"
ARTIFACT_DIR = "infra/artifacts"
ARTIFACT_FILE = f"{ARTIFACT_DIR}/ssl-info.json"

def run_aws_command(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        return json.loads(result.stdout) if result.stdout else None
    except subprocess.CalledProcessError as e:
        print(f"AWS CLI Error: {e.stderr}")
        return None

def request_cert():
    print(f"Requesting certificate for {DOMAIN}...")
    cmd = [
        "aws", "acm", "request-certificate",
        "--domain-name", DOMAIN,
        "--validation-method", "DNS",
        "--subject-alternative-names", *SANs,
        "--region", REGION,
        "--profile", PROFILE
    ]
    response = run_aws_command(cmd)
    if response:
        cert_arn = response['CertificateArn']
        print(f"Certificate Requested. ARN: {cert_arn}")
        return cert_arn
    return None

def get_validation_records(cert_arn):
    print("Waiting for DNS validation records to be generated...")
    cmd = [
        "aws", "acm", "describe-certificate",
        "--certificate-arn", cert_arn,
        "--region", REGION,
        "--profile", PROFILE
    ]
    while True:
        response = run_aws_command(cmd)
        if response:
            options = response['Certificate'].get('DomainValidationOptions', [])
            if options and 'ResourceRecord' in options[0]:
                records = []
                for opt in options:
                    records.append(opt['ResourceRecord'])
                return records
        
        time.sleep(5)
        print(".", end="", flush=True)

def main():
    os.makedirs(ARTIFACT_DIR, exist_ok=True)
    
    # Check if we already have a cert
    cmd = ["aws", "acm", "list-certificates", "--region", REGION, "--profile", PROFILE]
    certs = run_aws_command(cmd)
    cert_arn = None
    if certs:
        for c in certs['CertificateSummaryList']:
            if c['DomainName'] == DOMAIN:
                cert_arn = c['CertificateArn']
                print(f"Found existing certificate: {cert_arn}")
                break
            
    if not cert_arn:
        cert_arn = request_cert()
    
    if not cert_arn:
        print("Failed to get Certificate ARN.")
        sys.exit(1)
        
    records = get_validation_records(cert_arn)
    
    output = {
        "certificate_arn": cert_arn,
        "dns_validation_records": records,
        "cloudfront_alias": "d2hw28380i40hn.cloudfront.net"
    }
    
    with open(ARTIFACT_FILE, 'w') as f:
        json.dump(output, f, indent=2)
    
    print(f"\n\n--- SUCCESS ---")
    print(f"Artifacts saved to {ARTIFACT_FILE}")
    print(f"\nAdd these CNAME records to Namecheap Advanced DNS:")
    for r in records:
        print(f"  Name: {r['Name']}")
        print(f"  Value: {r['Value']}")
        print(f"  Type: CNAME")
    print(f"\nAlso add these for the site:")
    print(f"  Host: @ | Value: d2hw28380i40hn.cloudfront.net | Type: ALIAS")
    print(f"  Host: www | Value: d2hw28380i40hn.cloudfront.net | Type: CNAME")

if __name__ == "__main__":
    main()
