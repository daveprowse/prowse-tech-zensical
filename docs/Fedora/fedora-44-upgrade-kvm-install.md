---
title: "Fedora 44 Upgrade & KVM Install"
date: 2026-04-30
---

# Fedora 44 Upgrade & KVM Install

Fedora 44 was officially released on April 28th, 2026. So, of course, I wanted to upgrade my test Fedora system to it. My need to geek out is uncontrollable. In this post I'll update the system to Workstation version 44, check if my GNOME extension works, and install KVM and Ansible. Let's go!

## Summary of Fedora 44 Changes/Additions

- Fedora Workstation gets newer desktops:
  - GNOME 50
  - or, KDE Plasma 6.6
- Budgie 10.10 for a modern Wayland-based display stack.
- NTSYNC kernel module for improved gaming performance with Steam or Wine
- OpenSSL improvements (faster certificates)
- Nix package manager
- Ansible 13

## The Upgrade

I'm doing this on my system named *telemetry*. It is a SuperMicro-based "server" that runs Fedora Workstation (with the GNOME desktop). You may remember this system from a [previous post](../Archive/2026/supermicro-mb-bios-flash-the-bane-of-mankind.md):

![](../assets/ghost/images/2026/04/image.png)

*The repaired telemetry system. BIOS upgraded, new GT1030 GPU, and no hammers!*

While we could do this upgrade in the GUI (on this system), we'll naturally have to do it in the command line! Because we can. 😀

First step, update Fedora 43 (after a backup):

```
sudo dnf upgrade --refresh
```

and reboot. Then, download the Fedora 44 packages:

```
sudo dnf system-upgrade download --releasever=44
```

3 GB of downloads! Be prepared! Agree to the OpenPGP keys.

Then, *when ready*, trigger the upgrade offline:

```
sudo dnf5 offline reboot
```

Be sure to do this at a good time—no thunderstorms, or projects due. It can be time consuming. Also, upgrades have a way of making "changes" to your system, that may affect you negatively. Be ready!

My system took 14 minutes to complete the upgrade and reboot. As it is a server, rebooting was fairly slow, your mileage will vary! When complete, it logged in no problem.

## The Verification

You can run a `cat /etc/fedora-release` to verify the new version, or for more information, `cat /etc/os-release`.

Running a `fastfetch` showed the following:

![](../assets/ghost/images/2026/04/fedora-44-fastfetch.png)

*Fedora 44 with GNOME 50.1*

Fedora 44 up and running with GNOME version 50.1. GNOME was one of the main reasons to do the upgrade. I wanted to test my GNOME extension (Draw On Gnome) and make sure it works with GNOME 50.1. So I headed on over to the [extension page](https://github.com/daveprowse/Draw-On-Gnome) and installed it, enabled it, and started drawing on the screen:

![](../assets/ghost/images/2026/04/fedora-44-fastfetch-2.png)

*Draw on Gnome annotation tool.*

Apparently it works great. Up until this point I had only tested on Manjaro with GNOME 50.0. So that's good news.

I had also installed nomachine on this system so that I could control remotely from my main workstation (that was the main reason to install the GT1030 GPU). It works pretty well at 1080p 60 fps, but there is a weird color inversion going on. Probably just needs a reboot.

## KVM and Ansible

I also wanted to do some testing with the KVM virtualization platform and the Ansible configuration management tool on this system. Let's install those now.

### KVM

We'll start with KVM. This is one of the big reasons that I use Linux. It is such an awesome virtualization tool that I can't believe it. (pinch me!) The install is pretty easy on Fedora-based systems:

1. Enable virtualization support in the BIOS and check it in the terminal:

```
grep -E --color '(vmx|svm)' /proc/cpuinfo
```

If you see `vmx` (Intel) or `svm` (AMD) flags then you are in business.

2. Install the required packages:

```
sudo dnf install @virtualization
```

This installs everything you need including QEMU, KVM, libvirt, and virtual tools like virt-manager. Super awesome, and much easier than doing it on Debian/Ubuntu-based systems.

!!! success ""

    💡 For an in-depth video and article on installing and configuring KVM (on Debian), see [this link](../KVM/kvm.md).

3. Enable and start the `libvirtd` service. This is stopped and disabled by default (a good security precaution).

```console
sudo systemctl --now enable libvirtd
```

Verify that it is working with `systemctl status libvirtd`. You should see something similar to this:

![](../assets/ghost/images/2026/04/fedora-44-kvm.png)

*libvirtd active and enabled*

4. Grant user permissions for libvirt to yourself!

```
sudo usermod -aG libvirt $(whoami)
```

*Be sure to log out and log back in.*

You can check if your account is a member of libvirt with something like `groups <username>`.

5. Verify that KVM is loaded:

```
lsmod | grep kvm
```

You should see either kvm_intel or kvm_amd results.

6. Check versions of KVM and the `virsh` tool. For example:

![](../assets/ghost/images/2026/04/fedora-44-kvm-2.png)

*qemu-kvm version 10.2.2 and virsh version 12.0.0*

7. Run `virt-manager` to see if it all works! You should see something similar to this:

![](../assets/ghost/images/2026/04/fedora-44-kvm-3.png)

*Virtual Machine Manager, and new VM (just right-click QEMU/KVM)*

!!! warning ""

    🥨 Fantastic! Now I can test with KVM on the Fedora system. I run KVM heavily on my main workstation (Ubuntu), but I don't like to make changes there or do testing in the fear that I will break it. Now I have a good testing platform. Me like.

### Ansible

Now let's install Ansible. I use this all the time for configuration management of remote hosts. This installation is also super-easy on Fedora. Just install it with:

```console
dnf install ansible
```

You could also use pip, but I suggest going with the DNF package manager.

> Note: If you need a minimal install with just the essential CLI tools (such as `ansible-playbook`) then just install `ansible-core`.

Then, check the version: `ansible --version` to verify that it is installed. For example:

![](../assets/ghost/images/2026/04/fedora-44-ansible.png)

*Ansible installed version 2.20.*

That's it! Now I can configure my Terraformed infrastructure to my heart's content.

## Summary

Perfect! In this post, I upgraded the SuperMicro server to Fedora Workstation 44, taking advantage of GNOME 50.1. I also verified that my *Draw On Gnome* extension works properly. And I installed nomachine for remote control of the system. Plus I installed KVM and Ansible. I'm stoked to use this newly repaired and updated system for various testing. It's sitting pretty in the rack!

![](../assets/ghost/images/2026/04/fedora44-rack.jpg)

*Well, pretty... minus the cable management! 😠*

On to the next job!

---
