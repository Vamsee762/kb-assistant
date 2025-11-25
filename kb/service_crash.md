# Service Crashing Repeatedly

## Symptoms
- systemd shows restart loops  
- Exit codes like (core dumped)

## Commands
systemctl status <service>
journalctl -u <service> -n 100


## Root Causes
- Misconfigurations  
- Missing dependencies  
- Bad updates  
- Crashes/segfaults  

## Resolution
- Fix configs  
- Update packages  
- Roll back changes  
