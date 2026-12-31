-------------------------------------------------------------------LOG MONITOR------------------------------------------------------------------------------
A Python-based Linux security monitoring project built using Kali Linux. It monitors system logs, detects suspicious activities and displays security alerts through a live dashboard

>>> FEATURES : 
1. System Log Monitoring :- Monitors Linux system events and log activity.
2. Suspicious Activity Detection :- Identifies repeated failed authentication attempts.
3. IP Tracking :- Tracks IP Addresses associated with suspicious activity when available.
4. Security Alerts :- Generates alerts when failed login attempts reach a defined threshold which is 3.
5. Live Dashboard :- Displays monitoring statistics, suspicious IPs and service activity.
6. Report Generation :- Generates security reports containing monitoring information.  
7. JSON Data Storage :- Uses JSON to store dashboard information.

>>> TECHNNOLOGIES USED IN THIS PROJECT ARE AS FOLLOW :
- Kali Linux
- Python3
- Linux Journal (journalctl)
- Regular Expression (re)
- Subprocess
- JSON
- Colorama

>>> PROJECT FILES :
      Files                |           Description
------------------------------------------------------------
  main.py                  |   Main log monitoring program
  dashboard.py             |  Security monitoring dashboard
  report.py                |    Security report generation
  dashboard_data.json      |     Dashboard data storage
-------------------------------------------------------------  

>>> RECUIREMENRS :
* Kali Linux or another compatible system-based Linux distribution.
* Python3
* Colorama Python Package
* Access to System logs

>>> HOW TO RUN?
. Clone the repository :-
https://github.com/tanushreesahu61-ship-it/Log-Monitor.git

. Navigate into the project :-
cd Log-Monitor

. Run the monitoring program :-
python3 main.py

. Run the dashboard :-
python3 dashboard.py

. Generate the Report :-
python3 report.py
(Report can also be generate by terminating the main.py file using 'Ctrl + C')

>>> LEARNING OUTCOME :
~ Linux system live log monitoring
~ Python subprocess integration
~ Regular expression-based log parsing
~ Security event analysis
~ Authentication failure detection
~ Basic security monitoring and reporting

>>> PROJECT STATUS :
Completed a hand-on cybersecurity learning project using Kali Linux
