import yaml
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException
import sys
import os

def load_inventory(file_path):
    with open(file_path, 'r') as f:
        return yaml.safe_load(f)

def deploy_to_device(device_info, config_lines):
    print(f"[*] Connecting to {device_info['hostname']} ({device_info['ip']})...")
    try:
        # device_type: cisco_ios
        connection = ConnectHandler(
            device_type=device_info['device_type'],
            host=device_info['ip'],
            username=device_info['username'],
            password=device_info['password'],
        )
        
        print(f"[+] Connected to {device_info['hostname']}. Sending configurations...")
        output = connection.send_config_set(config_lines)
        print(f"[!] Output from {device_info['hostname']}:")
        print(output)
        
        connection.save_config()
        connection.disconnect()
        print(f"[+] Successfully configured {device_info['hostname']}.\n")
        
    except NetmikoTimeoutException:
        print(f"[!] Timeout connecting to {device_info['ip']}.")
    except NetmikoAuthenticationException:
        print(f"[!] Authentication failed for {device_info['ip']}.")
    except Exception as e:
        print(f"[!] An error occurred: {str(e)}")

def main():
    inventory_file = 'inventory.yaml'
    config_file = 'configs/base_config.txt'

    if not os.path.exists(inventory_file):
        print(f"Error: {inventory_file} not found.")
        sys.exit(1)

    if not os.path.exists(config_file):
        print(f"Error: {config_file} not found.")
        sys.exit(1)

    with open(config_file, 'r') as f:
        config_lines = [line.strip() for line in f if line.strip() and not line.startswith('!')]

    inventory = load_inventory(inventory_file)
    
    for device in inventory.get('devices', []):
        deploy_to_device(device, config_lines)
    
    input("\nProcess complete. Press Enter to exit...")

if __name__ == "__main__":
    main()
