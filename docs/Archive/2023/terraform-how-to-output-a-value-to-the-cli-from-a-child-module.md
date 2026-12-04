---
title: "Terraform - How to output a value to the CLI from a child module"
date: 2023-08-10
---

# Terraform - How to output a value to the CLI from a child module

The problem with outputs created within a child module is that they are not immediately accessible from the root module. So, a **terraform apply** (run from the root directory) will not output the values to the CLI by default.

To accomplish that we would need a second output—one written in the root module that calls on the output in the child module.

This video shows how to configure it so that the output in the child module is displayed in the terminal. See below for video and code.

<div class="video-lab-wrapper">
  <div class="video-lab-toolbar">
    <button type="button" class="video-popout-btn">Pop out video</button>
  </div>
  <div class="video-frame-slot">
<iframe
  src="https://www.youtube-nocookie.com/embed/PrfrRj3ZMr0"
  title="YouTube video player"
  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
></iframe>
</div>
</div>

---

I'm working with IAM users here because they build quickly and cost nothing (at least in my region as of the writing of this post).

## Directory/file structure

```bash
./tf-test
  main.tf
  /users_module
    users.tf
```

## main.tf

```hcl
# main.tf (within the main working directory/root module)

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  required_version = ">= 1.3.6"
}

provider "aws" {
  region = "us-east-2"
}

module "users_module" {
  source = "./users-module"
}

output "user_names" {
  value = module.users_module.name_of_all_users
}
```

## users.tf

```hcl
# users.tf (within the users_module child module/directory)

resource "aws_iam_user" "test_user" {
  name  = "person-${count.index}"
  count = 3
  tags = {
    time_created = timestamp()
    department   = "OPS"    
  }
}

output "name_of_all_users" {
  value = aws_iam_user.test_user[*].name
}
```

!!! info ""

    💡 Remember that the outputs in the root and child module are not the same. One calls on the other to display the value to the CLI:  
    root module output > child module output > CLI  
    Excellent.

---

### 🌎 Terraform Video Course

It's finally published! The *HashiCorp Certified Terraform Associate (003)* video course is ready for viewing on InformIT & O'Reilly*. Check it out at the links below.

**InformIT**

> **[HashiCorp Certified Terraform Associate (003) (Video Course) | InformIT](https://click.linksynergy.com/deeplink?id=g//2PZbywdw&mid=24808&murl=https://www.informit.com/store/hashicorp-certified-terraform-associate-003-video-course-9780138195397)**  
> 12+ Hours of Video Instruction Learn how to use Infrastructure as Code Using Terraform. HashiCorp Certified Terraform Associate (003) is your full resource to successfully study for this popular exam. With over 12 hours of training, you get comprehensive coverage of all exam objectives outlined by H…

**O'Reilly***

> **[HashiCorp Certified Terraform Associate (003)](https://learning.oreilly.com/videos/hashicorp-certified-terraform/9780138195366/)**  
> 19+ Hours of Video Instruction Learn how to use Infrastructure as Code Using Terraform. HashiCorp Certified Terraform Associate (003) is your full resource to successfully study for this popular exam. … - Selection from HashiCorp Certified Terraform Associate (003) [Video]

---
