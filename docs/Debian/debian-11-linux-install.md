---
title: "Debian 11 Linux Install (GUI) in a KVM Virtual Machine"
date: 2023-05-01
---

# Debian 11 Linux Install (GUI) in a KVM Virtual Machine

Let's install Debian 11 as a virtual machine. I'll be using KVM as my virtualization platform and installing Debian with the Gnome desktop. This will result in a nice, point-and-click, client workstation.

!!! warning ""

    🖥️ If you are interested in the installation of the server version of Debian (text-only) then see [this link](debian10-server.md).  
    For a video demonstrating the install of Debian 12, see [this link](debian-12-install-to-9-year-old-laptop.md).

## Ready the Virtual Machine

1. **Install a virtualization platform**. I'll be using KVM, but you might opt for [VirtualBox](https://www.virtualbox.org/wiki/Downloads) or others. That's up to you!
2. **Download Debian**. You can get the Debian OS from [this link](https://www.debian.org/distrib/). Typically, for an installation to a virtual machine, you will want the amd64 version of the ISO. Note that if you download a "Net" install version of an ISO then you will need an Internet connection—preferably broadband.
3. **Create a virtual machine**. Now, open your virtualization platform and create a virtual machine. Be sure to specify the .iso image of Debian that you downloaded previously.

!!! danger ""

    ⚠️ As of the writing of this article, VirtualBox will automatically install Debian 11 when you finish creating the virtual machine. You don't have to lift a finger! It will ultimately bring you to a login screen showing the user **vboxuser**. The password for this is **changeme**. Be sure to change the password right away! BTW, the root password is also **changeme**.  
    If the installation is not automated, continue to the step-by-step procedure below.

## VIDEO

Check out the video below for a hands-on demonstration of a Debian installation into a virtual machine. Read ahead for the written step-by-step procedure.

<div class="video-lab-wrapper">
  <div class="video-lab-toolbar">
    <button type="button" class="video-popout-btn">Pop out video</button>
  </div>
  <div class="video-frame-slot">
<iframe
  src="https://www.youtube-nocookie.com/embed/2wQ_CWCKVeA"
  title="YouTube video player"
  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
></iframe>
</div>
</div>

---

## Install Debian!

!!! warning ""

    🗒️ This is an installation of Debian 11 (known as **Bullseye**).

1. Double-click the virtual machine to begin the installation. The system should locate the Debian ISO image and attempt to boot off of it.
2. The first thing you will see is a menu screen. Select **Graphical Install** to use your mouse. If you like to work with the keyboard only, select **Install**.
3. Select your language. In the video I use **English**. Then click **Continue**.
4. Select your location. For example **United States**, then click **Continue**.
5. Select your keyboard layout and click **Continue**. That should automatically detect hardware and attempt to obtain an IP address automatically from a DHCP server on the network (or within your virtualization program).
6. Enter a hostname for the system. For example, **debian-11-client**. Click **Continue**.
7. (Optional) Enter a domain name if you need to, then click **Continue**.
8. Set up a root password. This is the main administrative account in Linux so be sure to set a lengthy and complex password. Type it, confirm it, make a note of it, and click **Continue**.
9. Create a user account. This will be the main account that you log in to Linux with. Pick a Full Name and then a username that makes you all giddy inside! Click **Continue**.
10. Configure a complex password for the user account, confirm it, and click **Continue**.
11. Select your time zone and click **Continue**.
12. Partition Disks. Here you can have the system partition your drives for you or you can do it manually. For the purposes of a virtual machine, we can simply select: **Guided - use entire disk** and click **Continue**.
13. Select the only virtual disk (VDA) listed and click **Continue**.
14. Now, decide on your partitions. For the purposes of this virtual machine, select **All files in one partition**. (Note that actual physical systems such as servers would often have at least the /home partition separate, and possibly on another drive.) Click **Continue**.
15. On the next screen select **Finish partitioning and write changes to disk**. Then, on the following screen, select **Yes** to write the changes to the disks and click **Continue**. That will then install the base system.
16. When it asks if you wish to scan more media, select **No**, then click **Continue**.
17. Select a Debian archive that is near to you. For example, I select **United States**, and then **deb.debian.org**. However, your choice might differ! Click **Continue**.
18. Enter a proxy server if necessary. If you are not sure, then you probably don't have one. Click **Continue**. Now, Debian will configure APT, and move on to the software selection options.
19. Enable or disable popularity contest. For our virtual machine, we will select **No** and click **Continue**.
20. Now, select the desktop environment that you want. Unless you want a different desktop, select **Debian desktop environment** and **Gnome**. (Note, if you want SSH capabilities, select that too.) Then click **Continue.** Now, Debian will install over a thousand packages. This may take a while! Multi-task!  
    (Note: If you wanted a true Debian "server", then this is where you would accomplish it—by deselecting all desktop environments.)
21. Click **Yes** for the GRUB boot loader (in most cases you want this on your primary drive) and click **Continue**.
22. Select the only drive available to you. In the case of a virtual machine, it might show /dev/vda. Click **Continue**.
23. The installation should now be complete. Click **Continue** to reboot the system.

!!! info ""

    🙂 YES! Debian is now installed. Login, and have fun!
