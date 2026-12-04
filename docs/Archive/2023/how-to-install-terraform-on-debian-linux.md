---
title: "How to Install Terraform on Debian Linux"
date: 2023-05-02
---

# How to Install Terraform on Debian Linux

Terraform is a program used to build infrastructure automatically—without having to access a cloud provider's console. Terraform files are an example of infrastructure as code (IaC). They are easily read—and written.

Terraform can automatically build, update, and destroy infrastructure. It can create all kinds of resources: virtual machines, users, network devices, and security components. It enables a person to work with multiple cloud providers (AWS, Azure, Google, etc...) and on-premises systems (VMware, KVM, Proxmox) and much more.

!!! success ""

    ✳️ Personally, I use the program a lot; it makes my workflow more efficient. My toolbox would be somewhat empty without it.

The Terraform program is developed by the company HashiCorp. It is freely downloadable.

Watch the following video to see how to install Terraform on Debian Linux. Read on for more information.

## Video

<div class="video-lab-wrapper">
  <div class="video-lab-toolbar">
    <button type="button" class="video-popout-btn">Pop out video</button>
  </div>
  <div class="video-frame-slot">
<iframe
  src="https://www.youtube-nocookie.com/embed/DeFgyfM1hHY"
  title="YouTube video player"
  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
></iframe>
</div>
</div>

---

Want to install Terraform yourself? See [this link](https://developer.hashicorp.com/terraform/downloads). There you will find source downloads and all of the package manager code snippets you need to install Terraform to Linux, macOS, and Windows.

!!! success ""

    💡 I highly recommend [homebrew](https://brew.sh/) for macOS and [Chocolatey](https://chocolatey.org/) for Windows. They incorporate most of the great features that Linux package managers use.

The code snippets can change over time, but here is an example for Debian Linux:

```
wget -O- https://apt.releases.hashicorp.com/gpg | gpg --dearmor | sudo tee /usr/share/keyrings/hashicorp-archive-keyring.gpg \

echo "deb [signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/hashicorp.list \

sudo apt update && sudo apt install terraform
```

The commands above setup the GPG keyring, install the HashiCorp repository, and install Terraform. Subsequent HashiCorp programs can simply be installed with the package manager. For example, if you wanted to install HashiCorp Vault:

```
sudo apt install vault
```

!!! success ""

    💡 You can also install from binary or from source.  
    [Go here](terraform-binary-install-linux.md) for an article/video on installing from binary.  
    Download the latest source code for Terraform from: <https://github.com/hashicorp/terraform>

When your installation is finished, check it with this command:

```
terraform version
```

That should display results similar to the following:

```
╰─>$ terraform version
Terraform v1.3.7
on linux_amd64
```

If you are using a Bash terminal, consider installing Terraform autocomplete:

```
terraform -install-autocomplete
```

Then restart your terminal so that subcommands can be completed with the tab key.

To learn more about Terraform, use the `terraform -help` command or see their [documentation](https://developer.hashicorp.com/terraform/docs), or both!

!!! abstract ""

    👀 Check out [Terraform](https://developer.hashicorp.com/terraform/docs). In my opinion, it should be included in the toolbox of every sysadmin and devops engineer.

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
