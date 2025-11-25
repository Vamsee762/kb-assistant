# SSH Authentication Failures
Run:
```
journalctl -u ssh -n 50
sudo cat /var/log/auth.log | grep 'Failed'
```
Fix passwords, unlock users, check sshd_config.
