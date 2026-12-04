---
title: "Webinar Setup"
date: 2023-01-29
---

# Webinar Setup

Welcome! Want to follow along with me during my live streams? Great!

In just about all of my live events I perform hands-on demonstrations. To follow along with these, set up your systems according to the suggestions listed below.

!!! info ""

    😄 Of course, this assumes that you can handle listening to my voice for a few hours!

**Quick Summary:** Use [VirtualBox](https://www.virtualbox.org/wiki/Downloads) and [Debian](https://www.debian.org/distrib/) (set up as NAT Network), and have SSH ready to go. When you create a new Debian virtual machine in VirtualBox, and answer the short list of questions, it will install everything automatically with the GNOME desktop. From there you are ready to do testing on the Debian virtual machine. Read on for details.

---

## Use Virtual Machines

As a best practice, use locally installed virtual machines (VMs). I say "best practice" because it is preferable to test new software in a separate, safe environment and not on your main system. Good virtualization options include:

- [VirtualBox](https://www.virtualbox.org/wiki/Downloads)
- [VMware Workstation](https://www.vmware.com/products/workstation-pro.html)
- [ESXi](https://customerconnect.vmware.com/en/evalcenter?p=free-esxi8)
- [KVM](https://www.linux-kvm.org/page/Main_Page)
- [Proxmox](https://www.proxmox.com/en/)

... and the list goes on. VirtualBox is a good choice for beginners because it's free, easy to use, and available on many platforms. However, as you progress, you might want to look into other virtualization tools.

!!! success ""

    ✳️ Personally, I use [KVM](../KVM/kvm.md) on my main Linux system. It's open source, **powerful**, and free. I also run Proxmox on a couple of servers in my lab.

I recommend installing Linux to your VM. Good options include Debian, CentOS, Ubuntu, Linux Mint, and Fedora (though there are plenty more great Linux distros). For demos, I often work with Debian because it is lightweight but functional. In my humble opinion, it is the ultimate testing environment!

!!! info ""

    💡 For all of my OS walk-throughs see [this link](linux-installs.md).

!!! success ""

    ✳️ Another option is to spin up your virtual machines on the cloud (AWS, Azure, Digital Ocean, Linode, etc...) Depending on the cloud provider you may encounter some networking hurdles, but it's usually quick and easy to set up a VM. However, a lot of the labs I do require that you have a local connection to the VM, which makes cloud-based systems difficult. Also, you **will** be charged a fee at some point (if not immediately). Be on the lookout for free or cheap tier pricing, and be sure to disable (and delete) your servers when you are done with them so that you don't continue to be charged. I have spoken.

!!! note ""

    ‼️ ****Warning!**** Make sure that you have permission before using any systems that are not yours, and please do **not** run any testing virtual machines in a production environment. This sort of behavior can get you in a heap of trouble.

---

## Configure NAT

I highly recommend using network address translation (NAT) mode for your virtual machines, and *not* bridged mode. This provides a layer of separation between your VMs and your LAN. In this type of setup, the VMs will be able to communicate with each other and the main host, but not with other systems on the LAN (by default). However, in VirtualBox, you will need to select "NAT Network", as opposed to the default "NAT". (This is also important if you are using Vagrant with VirtualBox.) Also, if you will be using VirtualBox, be sure to use the port forwarding technique for SSH.

!!! warning ""

    🗒️ For information about using VirtualBox, creating a NAT Network, and setting up port forwarding, see [****this link****](../VirtualBox/virtualbox.md).

---

## You'll Want SSH!

You will want to have an SSH client in order to connect to your virtual machines from your main host. For most of you, SSH will be installed by default. If not, check the following:

- **Windows:** Go to Settings > Apps. Then click the Optional features link. From here you can add the feature: OpenSSH Client. In some cases you might have to enable the OpenSSH service. Go to Run > services.msc, and then locate, enable and start the service there. You can also install OpenSSH with Chocolatey. (Install Chocolatey from this [link](https://chocolatey.org/install). Then, type `choco install openssh`.)
- **Linux:** You can install OpenSSH on any Linux client. For example, for Debian, type `apt install openssh-client`. For Fedora, use `dnf`. In some cases you might just need to enable and start the service as it may already be installed. To enable it type `systemctl enable sshd`. To start it, type `systemctl start sshd`.
- **macOS**: Install OpenSSH by opening a terminal (Applications > Utilities > Terminal) and then typing `sudo port install openssh`. You can also install OpenSSH with Homebrew. (Install Homebrew from [this link](https://brew.sh). Then, type `brew install openssh`.)

But again, most client operating systems today will have OpenSSH installed. If that is not the case, and the above options do not work, you can also consider other SSH client solutions: Putty (and derivatives), Kitty, MobaXterm, SecureCRT, and so on.

!!! warning ""

    🗒️ For a tutorial on SSH, see [this link](../SSH/ssh.md).

## Use an Editor!

In my webinars I use Vim as my text editor and VS Code as my IDE. Check out the articles/videos below for more on those.

> **[Introduction to Vim](../Vim/vim.md)**  
> Vim is a commonly used text editor. I use it everyday to work with programs, scripts, and especially, configuration files. The following video gives a very basic introduction to Vim. Read on for more information about Vim. Why Vim and not another editor like nano? Well, nano is a great

> **[VS CODE BASICS](../VS-Code/vs-code-basics.md)**  
> VS Code is probably the most important tool in my toolkit. I use it for developing, sysadmin work, and documentation. It is an excellent IDE.

---

!!! abstract ""

    🙏 And there you go. Thank you for reading this, and I hope to hear from you at one of my [live streams](https://www.oreilly.com/search/?q=Prowse&type=live-event-series&rows=10)!
