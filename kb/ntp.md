# Time Sync / NTP Issues

## Commands
timedatectl status
sudo systemctl restart systemd-timesyncd

## Checklist
- Incorrect timezone  
- No internet  
- Blocked NTP port (123)

## Fix
- Correct timezone:
sudo timedatectl set-timezone Asia/Kolkata
