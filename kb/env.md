# Environment Variable Not Loaded

## Causes
- Wrong shell  
- Wrong export location  
- Missing PATH updates  

## Fix
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc

