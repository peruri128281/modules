resource "aws_s3_bucket" "user-uploaded-files-v2410" {
  bucket        = var.bucket_name
  force_destroy = true

  tags = {
    Name = var.bucket_name
  }
}


