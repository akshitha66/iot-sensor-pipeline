# main.tf
provider "aws" {
  region = var.region
}

resource "aws_s3_bucket" "data_bucket" {
  bucket = var.s3_bucket_name
}

# IAM Role for AWS Glue
resource "aws_iam_role" "glue_role" {
  name = "glue-service-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "glue.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_role_policy_attachment" "glue_s3" {
  role       = aws_iam_role.glue_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonS3FullAccess"
}

resource "aws_iam_role_policy_attachment" "glue_logs" {
  role       = aws_iam_role.glue_role.name
  policy_arn = "arn:aws:iam::aws:policy/CloudWatchLogsFullAccess"
}

# Glue Job 1: Clean
resource "aws_glue_job" "clean_job" {
  name     = "clean-iot-data"
  role_arn = aws_iam_role.glue_role.arn
  command {
    name            = "glueetl"
    script_location = "s3://${aws_s3_bucket.data_bucket.bucket}/scripts/clean_job.py"
    python_version  = "3"
  }
  glue_version    = "4.0"
  number_of_workers = 2
  worker_type       = "G.1X"
}

# Glue Job 2: Process
resource "aws_glue_job" "process_job" {
  name     = "process-iot-data"
  role_arn = aws_iam_role.glue_role.arn
  command {
    name            = "glueetl"
    script_location = "s3://${aws_s3_bucket.data_bucket.bucket}/scripts/process_job.py"
    python_version  = "3"
  }
  glue_version    = "4.0"
  number_of_workers = 2
  worker_type       = "G.1X"
}

# IAM Role for SageMaker
resource "aws_iam_role" "sagemaker_role" {
  name = "sagemaker-execution-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "sagemaker.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_role_policy_attachment" "sagemaker_s3" {
  role       = aws_iam_role.sagemaker_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonS3FullAccess"
}

# SageMaker Model
resource "aws_sagemaker_model" "iot_model" {
  name               = "iot-xgboost-model"
  execution_role_arn = aws_iam_role.sagemaker_role.arn

  primary_container {
    image          = var.xgboost_image
    model_data_url = var.model_data_url
  }
}

# Endpoint Config
resource "aws_sagemaker_endpoint_configuration" "endpoint_config" {
  name = "iot-endpoint-config"

  production_variants {
    variant_name           = "AllTraffic"
    model_name             = aws_sagemaker_model.iot_model.name
    initial_instance_count = 1
    instance_type          = "ml.t2.medium"
  }
}

# Endpoint
resource "aws_sagemaker_endpoint" "iot_endpoint" {
  name                 = "iot-endpoint"
  endpoint_config_name = aws_sagemaker_endpoint_configuration.endpoint_config.name
}
