data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"]
  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-noble-24.04-amd64-server-*"]
  }
  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}
resource "aws_security_group" "app" {
  name        = "devops-flask-demo-sg"
  description = "Allow SSH from a restricted CIDR and HTTP demo access"
  ingress {
    description = "SSH from your IP only"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.ssh_cidr]
  }
  ingress {
    description = "Flask demo HTTP"
    from_port   = 5000
    to_port     = 5000
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
  tags = { Project = "devops-cloud-deployment" }
}
resource "aws_instance" "app" {
  ami                    = data.aws_ami.ubuntu.id
  instance_type          = var.instance_type
  vpc_security_group_ids = [aws_security_group.app.id]
  user_data              = <<-EOF_USERDATA
    #!/bin/bash
    set -eux
    apt-get update
    apt-get install -y docker.io
    systemctl enable --now docker
    docker run -d --restart unless-stopped -p 5000:5000 -e APP_ENV=aws smitama/devops-flask-app:1.0.0
  EOF_USERDATA
  tags                   = { Name = "devops-flask-demo" }
}
output "public_ip" { value = aws_instance.app.public_ip }
output "application_url" { value = "http://${aws_instance.app.public_ip}:5000" }
