import argparse
import json
import sys

def collect_instances(ec2):
    results = []
    for page in ec2.get_paginator("describe_instances").paginate():
        for reservation in page.get("Reservations", []):
            for instance in reservation.get("Instances", []):
                tags = {tag["Key"]: tag["Value"] for tag in instance.get("Tags", [])}
                results.append({
                    "id": instance["InstanceId"],
                    "name": tags.get("Name", ""),
                    "type": instance["InstanceType"],
                    "state": instance["State"]["Name"],
                })
    return results

def main():
    parser = argparse.ArgumentParser(description="Read-only EC2 inventory")
    parser.add_argument("--region", required=True)
    args = parser.parse_args()
    try:
        import boto3
        ec2 = boto3.client("ec2", region_name=args.region)
        print(json.dumps(collect_instances(ec2), indent=2))
        return 0
    except Exception as exc:
        print(f"Inventory failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
