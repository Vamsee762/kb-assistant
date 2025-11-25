# SSH Key Not Working

## Common Causes
- Wrong permissions  
- Wrong public key  
- Wrong user home dir

## Fix
chmod 700 ~/.ssh
chmod 600 ~/.ssh/authorized_keys

## Verify
ssh -v user@host
