from netmiko import ConnectHandler

# Device info
csr = {
    'device_type': 'cisco_ios',
    'host': '192.168.56.101',
    'username': 'cisco',
    'password': 'cisco123!',
    'secret': 'cisco',  # enable password
}

# Connect
net_connect = ConnectHandler(**csr)
net_connect.enable()

# 1. Show IP interface brief
output_ip = net_connect.send_command("show ip interface brief")
with open("/home/devasc/DevChal_folder/Task5/ip_interface_brief.txt", "w") as f:
    f.write(output_ip)

print("Saved show ip interface brief")

# 2. Configure loopback7
config_commands = [
    "interface loopback7",
    "ip address 14.15.16.17 255.255.255.0",
    "no shutdown"
]
net_connect.send_config_set(config_commands)
print("Configured loopback7")

# 3. Show running config for loopback7
output_lo7 = net_connect.send_command("show run interface lo7")
with open("/home/devasc/DevChal_folder/Task5/lo7_config.txt", "w") as f:
    f.write(output_lo7)

print("Saved show run interface lo7")

# Disconnect
net_connect.disconnect()
print("Done")
