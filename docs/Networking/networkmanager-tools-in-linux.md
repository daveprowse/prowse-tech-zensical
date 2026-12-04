---
title: "NetworkManager Tools in Linux"
date: 2024-05-06
---

# NetworkManager Tools in Linux

Check out this sample from the new [***Linux Networking - Basics and Beyond***](https://learning.oreilly.com/course/linux-networking/9780138358051/) video course. In this excerpt, I show how to work with networking tools in a NetworkManager-controlled Linux system.

There are at least six ways to modify the networking configuration on Linux systems that use NetworkManager. Use a Fedora Workstation or CentOS Workstation to view each of these. (Most of these are also available on other distros such as Debian and Ubuntu clients.)

## VIDEO

<iframe width="560" height="315" src="https://www.youtube.com/embed/-LFnPqbXz00?si=y_1sC2HS20L8rSwi" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

!!! danger ""

    Full video course available on [O'Reilly](https://learning.oreilly.com/course/linux-networking/9780138358051/) and [InformIT](https://click.linksynergy.com/link?id=g%2f%2f2PZbywdw&offerid=145238.248089780138357979&bids=145238.248089780138357979&bids=145238.248089780138357979&type=2&murl=https%3a%2f%2fwww.informit.com%2ftitle%2f9780138357979&). (For InformIT, use the code ****PROWSE70**** at checkout to receive a 70% discount.)

## Lab 13 ⚙️ Working with NetworkManager Tools

Let's show four options for configuring via NetworkManager.

- **Settings** - Right-click the desktop and select Settings. Then, locate the Network option. Finally, click the gear in the Wired section.

View all of the tabs on your system. In the figure we start with the Details tab. It shows that our IPv4 address is 10.0.2.55. You can make modifications to the IP settings in the IPv4 and IPv6 tabs.

- **nm-connection-editor** - Open a terminal and simply type `nm-connection-editor`. This will display a graphical tool that looks quite similar to Settings>Network.
- **nmtui** - Open a terminal and type `nmtui`. This is the NetworkManager tab-based user interface. It is a menu-driven system that is text only - it can run on a system with or without a desktop environment.
- **nmcli** - Open a terminal and type `nmcli`. This will show you the networking configuration. The nmcli tool can also be used to modify the configuration either as single commands or within the nmcli shell. This is a popular tool because of its depth, and the fact that you can use it on servers and clients because it runs in the command line only. There will be a segment dedicated to nmcli later in the course.

👍 **Great work!**

---

### **Full Video Course Available on** [**O'Reilly**](https://learning.oreilly.com/course/linux-networking/9780138358051/)**. and** [**InformIT**](https://click.linksynergy.com/link?id=g%2f%2f2PZbywdw&offerid=145238.248089780138357979&bids=145238.248089780138357979&bids=145238.248089780138357979&type=2&murl=https%3a%2f%2fwww.informit.com%2ftitle%2f9780138357979&)

---
