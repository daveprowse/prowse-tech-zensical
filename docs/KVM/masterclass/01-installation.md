# KVM Masterclass Part 1: Installation & Libvirt Setup

Companion walkthrough for setting up **KVM** and **libvirt** before diving into networking, storage pools, or OpenTofu automation.

## Video Walkthrough
<div class="video-lab-wrapper">
  <div class="video-lab-toolbar">
    <button type="button" class="video-popout-btn">Pop out video</button>
  </div>
  <div class="video-frame-slot">
<iframe
  src="https://www.youtube-nocookie.com/embed/GgAQw08zJzs"
  title="KVM Installation Walkthrough"
  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
></iframe>
</div>
</div>

## Lab Commands

### 1. Check CPU Virtualization Support

```bash
egrep -c '(vmx|svm)' /proc/cpuinfo
```

2. Install KVM & Libvirt Packages
```console
sudo apt update
sudo apt install -y qemu-kvm libvirt-daemon-system libvirt-clients bridge-utils virt-manager
sudo systemctl enable --now libvirtd
sudo usermod -aG libvirt "$USER"
```

3. Verify Service & Default Network
Bash
virsh list --all
virsh net-list --all
Updates & Courses
Want occasional notes when new labs or videos drop? Add your Kit form/link here, and link out to your Linux Courses and Discord from your site navigation/footer.