# Kernel Panic / System Not Booting
## Causes
- Corrupt initramfs
- Broken kernel update
- Failing or corrupted disk
- Bootloader issues

## Symptoms
- System drops into initramfs shell
- Kernel panic message during boot
- Boot loop after update

## Recovery Steps
### Regenerate initramfs
sudo update-initramfs -u -k all

### Check disk health
sudo smartctl -a /dev/sda
sudo fsck -f /dev/sda1

### Rebuild GRUB
sudo update-grub

### Reinstall kernel
sudo apt install --reinstall linux-image-$(uname -r)

## Resolution
- Fix corrupted initramfs
- Repair filesystem errors
- Rebuild GRUB bootloader
- Reinstall kernel packages
