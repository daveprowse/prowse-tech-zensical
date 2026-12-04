---
title: "Disable SSH root login in Linux (OpenSSH)"
date: 2024-07-11
---

# Disable SSH root login in Linux (OpenSSH)

SSH is commonly used to access and configure remote Linux servers. OpenSSH is a very widely used tool to make SSH connections. On many Linux distributions, root access is disabled by default. However, root access may be enabled on *some* systems you encounter (especially on the cloud). If it is enabled, it's important to disable it ASAP, as it is a security risk.

Check out the video below to learn how to disable the root login on a Linux system using OpenSSH.

### Here's how to do it:

1. On the OpenSSH system edit `/etc/ssh/sshd_config`
2. Find the line that says **PermitRootLogin** and set it to **no**.
3. Save the configuration.
4. Restart the OpenSSH server: `systemctl restart sshd`
5. Root access should now be denied.

## VIDEO

<iframe width="560" height="315" src="https://www.youtube.com/embed/KcgunCrg1IQ?si=fA-VqMnjZjwHShPI" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

!!! info ""

    📽️ Check out the *****Linux Security - Basics & Beyond***** video course: available on [O'Reilly](https://learning.oreilly.com/course/linux-security/9780135338001/) and [InformIT](https://click.linksynergy.com/link?id=g%2f%2f2PZbywdw&offerid=145238.248089780135338056&bids=145238.248089780135338056&bids=145238.248089780135338056&type=2&murl=https%3a%2f%2fwww.informit.com%2ftitle%2f9780135338056&). (For InformIT, use the code ****PROWSE70**** at checkout to receive a 70% discount.)

---
