# High CPU Usage Troubleshooting

Symptoms:
- System feels slow
- Commands lag
- CPU usage constantly 80–100%

Commands:
top
htop
ps aux --sort=-%cpu | head

Checklist:
1. Identify which process is consuming CPU.
2. Check for runaway processes or infinite loops.
3. Restart or kill the process if needed.
4. Review logs if system services are involved.

sudo systemctl restart <service>
sudo kill -9 <pid>

## Resolution
- Fix the misbehaving process  
- Patch/update the service  
- Adjust service configs or limits  
