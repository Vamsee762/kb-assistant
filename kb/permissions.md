# Unable to Mount Filesystem

## Symptoms
- mount: wrong fs type  
- fstab failures

## Commands
sudo mount -a
sudo blkid
sudo fsck /dev/sdX

## Fixes
- Correct /etc/fstab  
- Run fsck  
- Repair corrupted partitions  
