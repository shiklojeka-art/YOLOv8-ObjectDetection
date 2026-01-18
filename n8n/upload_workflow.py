import requests
import json
import os

url = "http://localhost:5678/api/v1/workflows"
headers = {
    "X-N8N-API-KEY": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhYjAyODAwMi0zODdjLTRkNzItODY0Yy0xODdhNmNlY2JiOGUiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzY4MTkxNTM5fQ.hz9QJduFaruc21JPn2cYWur3CiSL-qSYE6hkrkVyFWo",
    "Content-Type": "application/json"
}

try:
    with open("telegram_workflow.json", "r") as f:
        workflow_data = json.load(f)
    
    response = requests.post(url, headers=headers, json=workflow_data)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    print(f"Workflow ID: {response.json().get('id')}")

except Exception as e:
    print(f"Error: {e}")
