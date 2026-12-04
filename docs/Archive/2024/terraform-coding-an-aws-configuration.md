---
title: "Terraform: Coding an AWS Configuration"
date: 2024-08-13
---

# Terraform: Coding an AWS Configuration

🖳 ***Learn how to write Terraform code to automate the build of AWS infrastructure!***

!!! info ""

    💡 Watch the video below to see the hands-on lab!

In this sub-lesson, we’ll prepare an AWS configuration by coding it step-by-step within VSCode. This lab incorporates a Linux instance and AWS security groups.

You'll need the following to complete the lab:

- A system running Terraform
- An AWS account
- An AWS client configured on your workstation
- VSCode or a similar IDE
- Access to the video course repository: <https://github.com/daveprowse/tac-course>

**Enjoy the video and the lab!**

<iframe width="560" height="315" src="https://www.youtube.com/embed/9Ncg2f_hyR0?si=qKSL_hB0jnGjzFBk" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

!!! danger ""

    📽️ Check out the *****Hashicorp Certified Terraform Associate***** video course: available on [O'Reilly](https://learning.oreilly.com/course/hashicorp-certified-terraform/9780138195366/) and [InformIT](https://click.linksynergy.com/link?id=g%2f%2f2PZbywdw&offerid=145238.248089780138195397&bids=145238.248089780138195397&bids=145238.248089780138195397&type=2&murl=https%3a%2f%2fwww.pearsonitcertification.com%2ftitle%2f9780138195397&). (For InformIT, use the code ****PROWSE70**** at checkout to receive a 70% discount.)

---

Here's the solution for the main.tf file

```hcl
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 4.20"
    }
  }

  required_version = ">= 1.2.8"
}

provider "aws" {
  region = "us-east-2"
}

resource "aws_instance" "lesson_04" {
  ami           = "ami-0c7c4e3c6b4941f0f"
  instance_type = "t2.micro"
  vpc_security_group_ids = [
    aws_security_group.sg_ssh.id,
    aws_security_group.sg_https.id
  ]

  tags = {
    Name      = "Lesson-04-VM-SG"    
  }
}

resource "aws_security_group" "sg_ssh" {
  ingress {
    cidr_blocks = ["0.0.0.0/0"]
    protocol    = "tcp"
    from_port   = 22
    to_port     = 22
  }

  egress {
    cidr_blocks = ["0.0.0.0/0"]
    protocol    = "tcp"
    from_port   = 0
    to_port     = 0
  }
}

resource "aws_security_group" "sg_https" {
  ingress {
    cidr_blocks = ["192.168.0.0/16"]
    protocol    = "tcp"
    from_port   = 443
    to_port     = 443
  }

  egress {
    cidr_blocks = ["0.0.0.0/0"]
    protocol    = "tcp"
    from_port   = 0
    to_port     = 0
  }
}
```
