import time
import os
import json
from colorama import Fore,Style,init
init(autoreset = True)
while True:
    os.system("clear")
    print("\033[H",end = "")

    with open("dashboard_data.json","r") as file:
        data = json.load(file)
    print("=" * 150)
    print(Fore.WHITE + Style.BRIGHT + "                                                           LOG MONITOR DASHBOARD")
    print("=" * 150)

    print(Fore.CYAN +Style.BRIGHT + "\nSYSTEM STATUS")
    print("-" * 150)
    print(Fore.GREEN + Style.BRIGHT + "Status : Active")

    print(Fore.CYAN + Style.BRIGHT +  "\nSECURITY OVERVIEW")
    print("-" * 150)
    print(Fore.RED + Style.BRIGHT + "Total Failed Attempts : " ,data["failed_attempts"])
    print(Fore.RED + Style.BRIGHT +  "Suspicious IP Address : ",data["suspicious_ips"])
    print(Fore.RED + Style.BRIGHT + "Alerted IPs : ",data["total_alert"])

    print(Fore.CYAN + Style.BRIGHT + "\nSERVICE STATISTICS")
    print("-" * 150)
    for service,count in data["services"].items():
        print(Fore.YELLOW + Style.BRIGHT + f"{service : <20}:" + Fore.WHITE + f" {count}")

    print(Fore.CYAN + Style.BRIGHT +" \nTop Suspicious IP Address")
    print("-" * 150)
    top_ips = sorted(data["top_ips"].items(),key = lambda item : item[1],reverse = True)
    for ip,count in top_ips[:5]:
        print(Fore.RED + Style.BRIGHT + f"{ip:<25} Failed Attempts : {count}")

    print(Fore.CYAN + Style.BRIGHT + "\nALERT SUMMARY")
    print("-" * 150)
    with open("security_alerts.log","r") as file:
        alerts = file.readlines()
    high_alerts = sum("HIGH" in alert for alert in alerts)
    medium_alerts = sum("MEDIUM" in alert for alert in alerts)
    low_alerts = sum("LOW" in alert for alert in alerts)
    total_alerts = high_alerts + medium_alerts + low_alerts
    if alerts:
        for alert in alerts[-12:]:
            print(Fore.GREEN + alert.rstrip())
    else:
        print(Fore.GREEN + Style.BRIGHT + "No security alerts recorded yet.")
    print(Fore.RED + Style.BRIGHT + f"\nHigh Alerts : {high_alerts}")
    print(Fore.YELLOW + Style.BRIGHT + f"\nMedium Alerts : {medium_alerts}")
    print(Fore.GREEN + Style.BRIGHT + f"\nLow Alerts : {low_alerts}")
    print(Fore.CYAN + Style.BRIGHT + f"\nTotal Alerts : {total_alerts}")
    print("=" * 150)

    for remaining in range(5,0,-1):
        print(Fore.YELLOW + Style.BRIGHT + f"\rNext refresh in : {remaining} seconds",end = "",flush = True)
        time.sleep(1)
