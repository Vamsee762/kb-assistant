# Network Connectivity Issues (Ping/ICMP)

## Symptoms
- Cannot reach external/internal hosts  
- Intermittent connectivity  
- Packet loss

## Diagnostic Commands
ping -c 4 google.com
traceroute google.com
ip a
ip route

## Checklist
1. Verify IP configuration  
2. Check gateway route  
3. Check DNS resolution  
4. Check firewall/ICMP blocks

## Resolution
- Fix network config, firewall rules, or DNS  
