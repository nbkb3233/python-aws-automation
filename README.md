# Python AWS EC2 Inventory

A read-only cloud automation CLI that lists EC2 instance IDs, names, types, and states in a selected region.

This is a personal learning/demo project, not an implementation from a previous employer. It is designed to be reviewed, run, and extended independently.

## Architecture and how it works

Boto3 obtains a regional EC2 client. A paginator iterates API pages to avoid incomplete results on larger accounts. The collector is dependency-injected so tests use fake data, without credentials.

## Quick start

Requires Python 3.10+; live usage also requires Boto3 and your usual authorized AWS credential chain.

```bash
python -m unittest discover -v
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python inventory.py --region us-east-2
```
Use an authorized role with ec2:DescribeInstances; the script creates no cloud resources.

## Troubleshooting and limitations

Verify region, identity, permissions and network access if the API fails. In production use role-based authentication, structured logging, retry configuration and controlled output handling. Live AWS access was not used to verify this demo.

## Interview discussion

Explain what you validated, what you changed, how you would diagnose a failure, and what additional controls would be required before a production rollout. Never claim a production deployment based on this demo alone.
