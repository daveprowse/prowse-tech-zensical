---
title: "Basic Usage of  OpenSSH"
date: 2023-02-01
---

# Basic Usage of  OpenSSH

SSH is the Secure Shell, and it is widely used to remotely control computers from the command line.  
Here's a typical example of a connection to another computer via SSH:

`ssh user@10.0.2.4`

With that command we make an SSH connection to the remote computer that has the IP address 10.0.2.4. Typically, if we know the password for the user account *user* then we will be able to login to that remote system.

While there are a lot of SSH utilities available, the one I use the most is OpenSSH. This works directly in the command line and is one of the tools I rely on the most.

Here's an introductory video on using OpenSSH. It demonstrates connections between a host computer and virtual machines in VirtualBox. Enjoy!

<div class="video-lab-wrapper">
  <div class="video-lab-toolbar">
    <button type="button" class="video-popout-btn">Pop out video</button>
  </div>
  <div class="video-frame-slot">
<iframe
  src="https://www.youtube-nocookie.com/embed/YXmu8N_PfA8"
  title="YouTube video"
  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
></iframe>
</div>
</div>

**Some commands on Linux:**

- Check if OpenSSH is installed:

`ssh -V`

- Check if an openssh server is running:

`systemctl status sshd`

- Install openssh server (on Debian/Ubuntu):

`apt install openssh-server`

- Install openssh client (on Debian/Ubuntu):

`apt install openssh-client`

> Note: If you are not using Debian or Ubuntu, replace `apt` with your Linux distribution's package manager.

You can install it in Windows with [Chocolatey](https://chocolatey.org/install) (type `choco install openssh`), or in macOS with [Homebrew](https://brew.sh/) (type `brew install openssh`).

---

> Note: VirtualBox users will have to use the port forwarding trick, and connect with a command similar to this:

> `ssh user@127.0.0.1 -p 2222`

> See [this link](../VirtualBox/virtualbox.md) to find out how to enable and use port forwarding in VirtualBox.

You might also be interested in SSH connection manager utilities such as Putty, Solar Putty, MobaXterm, mRemoteNG, SecureCRT, and Kitty. If you have a lot of SSH connections that you make on a daily basis, a connection manager can make things a bit easier for you.

---

!!! abstract ""

    👍 Thank you for reading this post. I hope you benefit from it!
