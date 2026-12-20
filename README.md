# Modern Network Threats and Countermeasures

## Project Overview
This project studies modern network threats and defensive techniques through network discovery, packet capture, protocol analysis, simulated attack data, and security research.

## Objectives
- Study IP spoofing and TCP SYN flooding.
- Understand DDoS, botnets, and crimeware.
- Analyze network traffic using Wireshark and tcpdump.
- Perform network discovery using Nmap.
- Evaluate firewall and VPN security.
- Develop a hypothetical network threat model.

## Tools Used
- Python
- Nmap
- Wireshark / TShark
- tcpdump
- Ping and Traceroute
- Pandas and Matplotlib

## Project Structure
- `threat_model/` – Network threat model and architecture.
- `datasets/` – Synthetic attack analysis dataset.
- `attack_analysis/` – Protocol attack and threat research.
- `countermeasures/` – Security recommendations.
- `logs/` – Packet captures and analysis logs.
- `screenshots/` – Practical evidence.
- `Modern_Network_Threats_Final_Report.docx` – Project report.
- `Modern_Network_Threats_Final_Report.pdf` – PDF report.

## Practical Experiments
1. Network connectivity testing using ping.
2. Route analysis using traceroute.
3. Localhost service discovery using Nmap.
4. Packet capture and protocol analysis.
5. Dedicated ICMP traffic capture.
6. Synthetic TCP SYN flood pattern analysis.
7. Firewall and VPN security evaluation.

## SYN Simulation Results
| Scenario | SYN Packets | ACK Packets | Incomplete Rate |
|---|---:|---:|---:|
| Normal Traffic | 20 | 19 | 5% |
| Simulated SYN Flood | 500 | 3 | 99.4% |

The SYN flood dataset is synthetic and does not represent a live attack.

## Safety Note
Practical analysis used local systems, ordinary captured traffic, and synthetic datasets. No unauthorized network attacks were performed.
