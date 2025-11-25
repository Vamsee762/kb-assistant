# High Memory Usage / Memory Leak

## Symptoms
- Swap usage increasing  
- System lag  
- OOM killer events in logs

## Diagnostic Commands
free -h
vmstat 1 5
ps aux --sort=-%mem | head

## Checklist
1. Identify top memory consumers  
2. Check for memory leaks in long-running apps  
3. Inspect service logs  
4. Restart affected service  
5. Add swap temporarily:
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile

## Resolution
- Fix leaks, upgrade package/software, tune configs  
