import subprocess
import re
from datetime import datetime
import json
import os
from colorama import Fore,Style,init
init(autoreset = True)

print(Fore.WHITE + Style.BRIGHT + "                                                                   Log Monitor")
print(Fore.CYAN + Style.BRIGHT + "Monitoring live system logs...")
print("To Stop : Press Ctrl + C\n")

#Removing old records from security_alerts.log
open("security_alerts.log","w").close()

def update_dashboard():
    data = {
        "failed_attempts" : failed_attempts,
        "suspicious_ips" : len(failed_ips),
        "total_alert" : len(alerted_ips),
        "services" : service_counts,
        "top_ips" : failed_ips
}
    with open("dashboard_data.json","w") as file:
        json.dump(data,file,indent = 4)

failed_attempts = 0
alert_threshold  = 3
alert_triggered = False
failed_ips = {}
alerted_ips = set()
service_counts = {
    "SSH" : 0,
    "SUDO" : 0,
    "CRON" : 0,
    "SYSTEM LOGIN" : 0,
    "PAM" : 0,
    "UNKNOWN" : 0
}
process = subprocess.Popen(["journalctl","--no-pager","-n","50","-f","-o","short-iso"],
stdout = subprocess.PIPE,
stderr = subprocess.PIPE,
text = True)
update_dashboard()
try:
    for line in process.stdout:
        if "sshd" in line.lower():
            service = "SSH"
        elif "sudo" in line.lower():
            service = "SUDO"
        elif "cron" in line.lower():
            service = "CRON"
        elif "login" in line.lower() or "getty" in line.lower():
            service = "SYSTEM LOGIN"
        elif "pam" in line.lower():
            service = "PAM"
        else:
            service = "UNKNOWN"

        if re.search(r"failed password|incorrect password attempts",line,re.IGNORECASE):
            print("Service : ",service)
            failed_attempts += 1
            service_counts[service] += 1
            print("Failed events for ",service,":",service_counts[service])
            username = re.search(r"for (?:invalid user )?(\S+)",line)
            ip_address = re.search(r"from\s+([0-9a-fA-F:.]+)",line)
            severity = "LOW"
            if ip_address:
                ip = ip_address.group(1)
                failed_ips[ip] = failed_ips.get(ip,0) + 1 #Counts Failed Attempts
                print("\nFailed attempts from the IP : ",ip,failed_ips[ip])
                if failed_ips[ip] == 2:
                    severity = "MEDIUM"
                elif failed_ips[ip] >= 3:
                    severity = "HIGH"
                if failed_ips[ip] >=alert_threshold and ip not in alerted_ips:
                    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                    ip_alert = (f"\nHIGH! Repeated failed login detected.\n"
                                f"IP Address : {ip}\n"
                                f"Failed attempts : {failed_ips[ip]}\n"
                                f"User : {username.group(1) if username else 'Not Available'}\n"
                                f"Time : {timestamp}")
                    print(Fore.RED + Style.BRIGHT + ip_alert)
                    with open("security_alerts.log","a") as file:
                        file.write(ip_alert + "\n\n")
                    alerted_ips.add(ip)
            print(Fore.YELLOW + Style.BRIGHT + "Severity : " + severity)
            print(Fore.RED + Style.BRIGHT + "WARNING!! Failed authentication :" + line.strip())
            if username:
                print("Username : ",username.group(1))

            if ip_address:
                print("IP Address : ",ip_address.group(1))
            print("Total failed attempts : ",failed_attempts)
            update_dashboard()
        elif re.search(r"accepted password|accepted publickey",line,re.IGNORECASE):
            print(Fore.GREEN + Style.BRIGHT + "\nSUCCESS!!Successful SSH login :  " + line.strip())
            found = re.search(r"from\s+([0-9a-fA-F:.]+)",line)
            if found and failed_ips.get(found.group(1),0) >= alert_threshold:
                alert = (f"HIGH! Successful login after repeated failure.\n"
                         f"IP Address : {found.group(1)}\n"
                         f"Time : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
                print(Fore.RED + Style.BRIGHT + alert)
                with open("security_alerts.log","a") as file:
                    file.write(alert + "\n\n")
        elif "sudo" in line.lower():
            print(Fore.CYAN + Style.BRIGHT + "\nSudo Activity : " + line.strip())
        elif "session opened" in line.lower():
            print(Fore.MAGENTA + Style.BRIGHT + "\nSession Activity : " + line.strip())
        elif "cron" in line.lower():
            print(Fore.BLUE + Style.BRIGHT + "\nCron Activity : " + line.strip())
        else:
            print(Style.DIM + "\nUnclassified Event : "+ line.strip())

except KeyboardInterrupt:
    print(Fore.YELLOW + Style.BRIGHT + "\n Monitoring has been STOPPED")
finally:
    process.terminate()
    process.wait()
    subprocess.run(["python3","report.py"])
