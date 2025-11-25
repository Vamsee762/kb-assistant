# Service Listening on Wrong Interface

## Commands
sudo ss -tulpn

## Checklist
- Service bound to 127.0.0.1 instead of 0.0.0.0  
- Wrong config file  

## Fix
- Modify bind-address / listen directive 
