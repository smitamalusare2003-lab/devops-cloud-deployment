variable "aws_region" {
  description = "AWS region for the demo EC2 instance"
  type        = string
  default     = "ap-south-1"
}
variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}
variable "ssh_cidr" {
  description = "Your public IPv4 CIDR for SSH, e.g. 203.0.113.10/32. Never use 0.0.0.0/0."
  type        = string
}
