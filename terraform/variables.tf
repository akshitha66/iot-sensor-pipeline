variable "region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "us-east-1"
}

variable "s3_bucket_name" {
  description = "S3 bucket to store scripts and data"
  type        = string
}

variable "xgboost_image" {
  description = "SageMaker XGBoost container image URI"
  type        = string
}

variable "model_data_url" {
  description = "S3 path to the trained model tar.gz file"
  type        = string
}
