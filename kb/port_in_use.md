# Port Already In Use

## Symptoms
- "Address already in use" errors  
- Service fails to start

## Diagnostic
sudo lsof -i :8080
sudo ss -tulpn | grep 8080

## Resolution
1. Kill process:
sudo kill -9 <pid>
2. Change service port  
3. Fix duplicate service bindings  
