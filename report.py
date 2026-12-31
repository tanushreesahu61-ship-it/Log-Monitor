import json
from datetime import datetime
from colorama import Fore,Style,init
init(autoreset = True)

with open("dashboard_data.json") as file:
    data = json.load(file)
with open("security_alerts.log") as file:
    alerts = file.read().strip() or "No alerts recorded."
generated = f"Generated : {datetime.now() : %d-%m-%Y %H:%M:%S}"
failed = f"Failed attempts : {data['failed_attempts']}"
ips = f"Suspicious IPs : {data['suspicious_ips']}"

print("\n" + "=" * 150)
print(Fore.WHITE + Style.BRIGHT + "                                      LOG MONITOR REPORT")
print("=" * 150)
print(Fore.GREEN + generated)
print(Fore.YELLOW + Style.BRIGHT + failed)
print(Fore.YELLOW + Style.BRIGHT + ips)
print(Fore.CYAN + Style.BRIGHT + "\nALERTS")
print("-" * 150)
print(Fore.RED + Style.BRIGHT + alerts)
print("=" * 150)

with open("report.txt","w") as file:
    file.write(f"LOG MONITOR REPORT\n{generated}\n\n"
               f"{failed}\n\nALERTS\n{alerts}\n")
