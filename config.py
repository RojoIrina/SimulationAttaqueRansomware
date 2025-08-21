# Configuration de la simulation
SIMULATION_CONFIG = {
    "trojan_name": "UtilitaireSystèmePlus.exe",
    "download_duration": 5,  # secondes
    "install_duration": 8,   # secondes
    "malware_duration": 10,  # secondes
    "system_info": {
        "os": "Windows 10",
        "version": "22H2",
        "username": "Utilisateur",
        "hostname": "PC-PERSONNEL",
        "ip_address": "192.168.1.42"
    },
    "system_files": [
        "config_system.ini",
        "boot_settings.cfg",
        "network_config.xml"
    ]
}