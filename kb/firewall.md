# Firewall Blocking Traffic

## Symptoms
- Service reachable locally but not remotely  
- CURL/Telnet timeout

## Commands
sudo ufw status
sudo iptables -L -n -v
sudo ss -tulpn

## Checklist
1. Allow service port:
sudo ufw allow 8080/tcp

2. Verify iptables rules  
3. Confirm service binds to correct interface  

## Resolution
- Update rules, allow ports, reload firewall  
