"""
Debug script to check current job status
"""
import requests
import json

# Check if there are any active jobs
response = requests.get('http://localhost:5000/api/status/job_1760631087883')

if response.status_code == 200:
    job = response.json()
    print("Current Job Status:")
    print(json.dumps(job, indent=2))
else:
    print(f"Error: {response.status_code}")
    print(response.text)
