# Cron Jobs Not Running

## Checklist
- Wrong cron syntax  
- Missing newline  
- Script not executable  
- Incorrect PATH  
- No absolute paths

## Commands
crontab -e
crontab -l
grep CRON /var/log/syslog

## Fix
- Use full absolute paths  
- Add PATH manually in script  
