# IoT Sensor Data Pipeline with AWS, Terraform, Glue & SageMaker

This project implements a complete IoT sensor data processing and machine learning pipeline on AWS using Terraform for infrastructure automation. It simulates sensor data, processes it with AWS Glue, trains an ML model using SageMaker, and deploys the model for real-time inference.

---

## 📌 Features

- ✅ Simulated sensor data generation (Temperature, Humidity, Timestamp)
- ✅ Uploads raw data to S3 using AWS CLI
- ✅ ETL with AWS Glue (Cleaning & Aggregation using Window Functions)
- ✅ ML Model training and deployment with SageMaker
- ✅ Model endpoint invocation via Python
- ✅ Infrastructure fully automated using Terraform

---

## 📁 Project Structure

```plaintext
.
├── data/                     # Sample sensor data files
├── glue-scripts/            # Python scripts for Glue jobs
│   ├── clean_job.py
│   └── process_job.py
├── ml/                      # ML scripts for SageMaker
│   ├── train.py
│   └── invoke.py
├── terraform/               # Terraform infrastructure setup
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── glue.tf
├── .gitignore
├── README.md
---------

Steps to Run this Project

# Commands for IoT Sensor Data Pipeline with AWS, Terraform, Glue & SageMaker

## 1. Clone the Repository
git clone https://github.com/akshitha66/iot-sensor-pipeline.git
cd iot-sensor-pipeline

## 2. Terraform Initialization and Deployment
cd terraform
terraform init
terraform plan
terraform apply

## 3. Generate Sample Sensor Data
python generate_data.py

## 4. Upload Data to S3
aws s3 cp data/sample_data.csv s3://your-bucket-name/raw-data/

## 5. Trigger Glue Jobs
aws glue start-job-run --job-name clean-job
aws glue start-job-run --job-name process-job

## 6. Train and Deploy Model Using SageMaker
cd ml
python train.py

## 7. Invoke Deployed Model Endpoint
python invoke.py
