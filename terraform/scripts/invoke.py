import boto3
import json

# Replace with your AWS region
REGION = 'us-east-1'

# Your SageMaker endpoint name
ENDPOINT_NAME = 'iot-endpoint'  # Change if you named it differently

# Create SageMaker runtime client
client = boto3.client('sagemaker-runtime', region_name=REGION)

# Sample input data in expected format (list of features per instance)
# Based on your model’s expected input (e.g., temperature only)
payload = [
    [60.0],
    [45.5]
]

# Convert data to CSV string because your model expects CSV, not JSON
def to_csv(data):
    # Each inner list becomes a CSV row, values comma separated
    return '\n'.join([','.join(map(str, row)) for row in data])

csv_payload = to_csv(payload)

try:
    response = client.invoke_endpoint(
        EndpointName=ENDPOINT_NAME,
        ContentType='text/csv',  # Important: SageMaker model expects CSV input
        Body=csv_payload
    )

    result = response['Body'].read().decode('utf-8')
    print("Prediction result:", result)

except Exception as e:
    print("Error invoking endpoint:", e)
