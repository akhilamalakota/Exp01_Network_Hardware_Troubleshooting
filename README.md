# Experiment 1 — Identification of Network Hardware and Network Troubleshooting

## Aim
To identify standard network hardware components (NIC, switch, router, Ethernet cable)
and to use network configuration and diagnostic commands to troubleshoot connectivity
issues in a small office network.

## Objectives
- Identify the function of a NIC, switch, router and Ethernet cable.
- View the IP configuration of a Windows computer (`ipconfig /all`).
- Use basic network configuration and diagnostic commands (`getmac`, `ping`, `nslookup`, `tracert`).
- Interpret the output to locate common network problems.

## Requirements
- Windows 10/11 computer with a network interface card.
- Command Prompt.
- Internet connection (for `nslookup` and `tracert`).

## Files
| File | Description |
|---|---|
| `network_diagnostics.py` | Runs the diagnostic commands and prints/saves a report. |
| `network_report.txt` | Generated report after running the script. |
| `screenshots/` | Output screenshot used in the day-to-day record sheet. |

## How to run
```bat
cd Exp01_Network_Hardware_Troubleshooting
python network_diagnostics.py --quick
```
Full run (includes `tracert`, which can take a few seconds):
```bat
python network_diagnostics.py
```

## Important commands
| Command | Purpose |
|---|---|
| `ipconfig` | Displays basic IP configuration. |
| `ipconfig /all` | Detailed adapter configuration, MAC address, DHCP and DNS. |
| `ping 127.0.0.1` | Tests the local TCP/IP stack. |
| `ping 192.168.1.1` | Tests connectivity to the default gateway (replace with your gateway). |
| `ping 8.8.8.8` | Tests reachability to an external IP address. |
| `nslookup google.com` | Tests DNS name resolution. |
| `tracert google.com` | Displays the route to a destination. |
| `getmac` | Displays MAC addresses of network interfaces. |

## Result
The hardware components were identified and the diagnostic commands were executed
successfully. `ping 127.0.0.1` verified the local stack, `ipconfig /all` showed the
adapter configuration, and `nslookup`/`tracert` verified DNS and routing.

## Note
`192.168.1.1` is an example gateway address. Replace it with the gateway shown by
`ipconfig` on your machine before interpreting the result.
