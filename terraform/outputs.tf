output "s3_bucket_name" {
  value = aws_s3_bucket.data_bucket.bucket
}

output "glue_clean_job_name" {
  value = aws_glue_job.clean_job.name
}

output "glue_process_job_name" {
  value = aws_glue_job.process_job.name
}

output "sagemaker_endpoint_name" {
  value = aws_sagemaker_endpoint.iot_endpoint.name
}
