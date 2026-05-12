terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

variable "environment" {
  type        = string
  description = "Deployment environment name"
  default     = "dev"
}

variable "region" {
  type        = string
  description = "Primary AWS region"
  default     = "af-south-1"
}

provider "aws" {
  region = var.region
}

resource "aws_s3_bucket" "media" {
  bucket = "gdtp-${var.environment}-media"
}

output "media_bucket" {
  value = aws_s3_bucket.media.bucket
}
