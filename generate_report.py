from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image,
    PageBreak, Table, TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from pathlib import Path

BASE = Path(__file__).parent
SCREENSHOTS = BASE / "screenshots"

sections = [
("1. Introduction", [
"This project investigates modern network threats and practical countermeasures through network discovery, packet capture, traffic analysis, simulated attack data, and security research.",
"Network security is essential for protecting information, maintaining service availability, and preventing unauthorized access."
]),
("2. Project Objectives", [
"Understand common network threats, including IP spoofing, SYN flooding, DDoS, botnets, and crimeware.",
"Use ping, traceroute, Nmap, Wireshark, TShark, and tcpdump for network analysis.",
"Examine packet captures and identify common network protocols.",
"Evaluate firewall and VPN security controls.",
"Develop a hypothetical organizational network threat model."
]),
("3. Network Threat Model", [
"The hypothetical organization contains employee computers, internal servers, databases, wireless access points, cloud applications, a firewall, and VPN infrastructure.",
"Potential threat actors include external cybercriminals, botnet operators, malicious insiders, and unauthorized network users.",
"Identified risks include IP spoofing, SYN flooding, DDoS, packet sniffing, phishing, and malware.",
"Recommended controls include network segmentation, MFA, encryption, firewalls, VPN access, monitoring, patching, and secure backups."
]),
("4. Tools and Environment", [
"Operating environment: macOS on an Apple Silicon Mac.",
"Tools: Nmap, Wireshark command-line utilities, TShark, tcpdump, ping, traceroute, Python, Pandas, and Matplotlib.",
"Python libraries were used for simulated traffic analysis and report generation."
]),
("5. Network Discovery and Connectivity Testing", [
"Ping: Four packets were transmitted to Google and four replies were received, resulting in 0% packet loss. The recorded average round-trip time was approximately 68.61 ms.",
"Traceroute: The destination was reached. Some intermediate hops did not respond, which can occur when routers filter or deprioritize traceroute probes.",
"Nmap: A service-version scan was performed against 127.0.0.1, the local machine. Seven TCP ports were reported open. The scan identified services or service fingerprints, but these results alone do not establish vulnerabilities."
]),
("6. Packet Capture and Protocol Analysis", [
"A packet capture was collected on the Wi-Fi interface and analyzed with Wireshark tools, TShark, and tcpdump.",
"The baseline capture contained TCP traffic, TLS application data, UDP traffic using port 443, and multicast DNS service-discovery traffic.",
"The baseline capture did not contain DNS or ICMP packets matching the filters used during that capture. This does not mean those protocols are absent from the network.",
"Some duplicate TCP acknowledgments were observed. These alone are not sufficient evidence of an attack or network failure."
]),
("7. Dedicated ICMP Analysis", [
"A separate ICMP capture was created while testing connectivity to 8.8.8.8.",
"The capture contained 12 ICMP packets: five Echo Requests, five corresponding Echo Replies, and two Destination Unreachable messages.",
"The Echo Replies demonstrate successful responses to the five ping requests. The additional unreachable messages were recorded separately and should be investigated if they recur."
]),
("8. IP Spoofing and Blind Spoofing", [
"IP spoofing involves falsifying the source IP address in network packets. Blind spoofing describes a scenario where the attacker cannot directly observe the responses and attempts to predict relevant network information.",
"Potential impacts include identity deception, unauthorized traffic, and abuse of trust relationships.",
"Defenses include ingress and egress filtering, source address validation, authenticated protocols, and avoiding IP addresses as the sole basis for authentication.",
"No live IP spoofing attack was performed in this project."
]),
("9. TCP SYN Flood Analysis", [
"A normal TCP connection uses a three-way handshake: SYN, SYN-ACK, and ACK.",
"A local synthetic dataset was created to compare normal traffic with a simulated SYN flood pattern. No flood traffic was sent to a real server.",
"Normal scenario: 20 SYN packets, 19 ACK packets, and one incomplete handshake, giving a calculated incomplete rate of 5%.",
"Simulated scenario: 500 SYN packets, 3 ACK packets, and 497 incomplete handshakes, giving a calculated incomplete rate of 99.4%.",
"The synthetic results illustrate how a high proportion of incomplete handshakes can indicate a potential SYN flood pattern. They are illustrative data, not measurements from a live attack."
]),
("10. DDoS, Botnets and Crimeware", [
"A DDoS attack uses multiple systems to overwhelm a target service. Common categories include volumetric, protocol, and application-layer attacks.",
"A botnet is a group of compromised devices controlled through command-and-control infrastructure. Botnets may be used for DDoS, spam, credential theft, and malware distribution.",
"Crimeware includes ransomware, banking trojans, credential stealers, keyloggers, and remote access trojans.",
"Defenses include traffic filtering, rate limiting, DDoS mitigation, endpoint protection, patching, secure backups, network segmentation, and user awareness."
]),
("11. Firewall and VPN Evaluation", [
"A firewall filters network traffic according to security rules and helps restrict unauthorized connections and unnecessary services.",
"A VPN provides an encrypted tunnel for communication and can support secure remote access.",
"Firewalls and VPNs have complementary roles. A firewall does not inherently encrypt traffic, and a VPN does not independently prevent malware, phishing, or compromised endpoints.",
"Recommended deployment includes secure VPN configuration, MFA, least-privilege access, firewall logging, and regular rule reviews."
]),
("12. Security Recommendations", [
"Apply ingress and egress filtering to reduce spoofed traffic.",
"Enable SYN cookies and suitable connection rate limits.",
"Use DDoS protection and application-layer filtering.",
"Monitor unexpected outbound traffic and isolate compromised devices.",
"Use TLS, HTTPS, and secure wireless encryption.",
"Apply MFA, strong authentication, and least-privilege access.",
"Patch operating systems and applications regularly.",
"Maintain protected backups and incident response procedures."
]),
("13. Conclusion", [
"This project demonstrated practical network discovery, packet capture, protocol analysis, and synthetic attack-pattern analysis. It also examined common network threats and evaluated defensive controls.",
"The findings support a layered security strategy combining firewalls, VPNs, encryption, authentication, monitoring, patch management, and incident response."
]),
("14. References", [
"RFC 791 – Internet Protocol: https://www.rfc-editor.org/rfc/rfc791",
"RFC 9293 – Transmission Control Protocol (TCP): https://www.rfc-editor.org/rfc/rfc9293",
"RFC 4987 – TCP SYN Flooding Attacks and Common Mitigations: https://www.rfc-editor.org/rfc/rfc4987",
"Nmap Reference Guide: https://nmap.org/book/man.html",
"Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/",
"tcpdump manual: https://www.tcpdump.org/manpages/tcpdump.1.html",
"NIST SP 800-41 Rev. 1 – Guidelines on Firewalls and Firewall Policy: https://csrc.nist.gov/pubs/sp/800/41/r1/final"
])
]

screens = [
("01_Tool_Installation.png", "Figure 1: Network security tool installation"),
("02_Ping_Analysis.png", "Figure 2: Ping connectivity test"),
("03_Traceroute_Analysis.png", "Figure 3: Traceroute analysis"),
("04_Nmap_Scan.png", "Figure 4: Localhost Nmap service scan"),
("05_Wireshark_Packet_Analysis.png", "Figure 5: Wireshark packet analysis"),
("06_Tcpdump_Packet_Capture.png", "Figure 6: Tcpdump packet capture"),
("07_ICMP_Traffic_Analysis.png", "Figure 7: ICMP packet analysis"),
("08_Network_Architecture.png", "Figure 8: Network architecture diagram"),
("09_SYN_Flood_Simulation.png", "Figure 9: Synthetic SYN flood comparison")
]

# WORD REPORT
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.7)
sec.bottom_margin = Inches(0.7)

doc.styles["Normal"].font.name = "Arial"
doc.styles["Normal"].font.size = Pt(10)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("MODERN NETWORK THREATS\nAND COUNTERMEASURES")
r.bold = True
r.font.size = Pt(22)

p = doc.add_paragraph("Practical Network Security Analysis and Defensive Measures")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph("")
p = doc.add_paragraph("PROJECT REPORT")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.runs[0].bold = True

doc.add_page_break()

for heading, paragraphs in sections:
    doc.add_heading(heading, level=1)
    for item in paragraphs:
        doc.add_paragraph(item)

doc.add_page_break()
doc.add_heading("15. Practical Evidence and Screenshots", level=1)

for filename, caption in screens:
    path = SCREENSHOTS / filename
    if path.exists():
        doc.add_paragraph(caption)
        doc.add_picture(str(path), width=Inches(5.8))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        doc.add_paragraph(f"Screenshot not found: {filename}")

docx_path = BASE / "Modern_Network_Threats_Final_Report.docx"
doc.save(docx_path)

# PDF REPORT
pdf_path = BASE / "Modern_Network_Threats_Final_Report.pdf"
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverTitle", parent=styles["Title"],
    fontSize=21, leading=27, alignment=TA_CENTER, spaceAfter=20
))
styles.add(ParagraphStyle(
    name="SectionHeading", parent=styles["Heading1"],
    fontSize=14, leading=18, spaceBefore=12, spaceAfter=8
))
styles.add(ParagraphStyle(
    name="BodyCustom", parent=styles["BodyText"],
    fontSize=9, leading=13, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="CaptionCustom", parent=styles["BodyText"],
    fontSize=8, alignment=TA_CENTER, spaceAfter=8
))

story = [
    Spacer(1, 1.5*inch),
    Paragraph("MODERN NETWORK THREATS<br/>AND COUNTERMEASURES", styles["CoverTitle"]),
    Paragraph("Practical Network Security Analysis and Defensive Measures",
              styles["BodyCustom"]),
    Spacer(1, 0.5*inch),
    Paragraph("<b>PROJECT REPORT</b>", styles["BodyCustom"]),
    PageBreak()
]

for heading, paragraphs in sections:
    story.append(Paragraph(heading, styles["SectionHeading"]))
    for item in paragraphs:
        story.append(Paragraph(item.replace("&", "&amp;"), styles["BodyCustom"]))

story.append(PageBreak())
story.append(Paragraph("15. Practical Evidence and Screenshots",
                       styles["SectionHeading"]))

for filename, caption in screens:
    path = SCREENSHOTS / filename
    if path.exists():
        story.append(Paragraph(caption, styles["CaptionCustom"]))
        img = Image(str(path))
        img._restrictSize(6.4*inch, 7.4*inch)
        story.append(img)
        story.append(Spacer(1, 10))

SimpleDocTemplate(
    str(pdf_path),
    pagesize=(8.5*inch, 11*inch),
    rightMargin=0.65*inch,
    leftMargin=0.65*inch,
    topMargin=0.6*inch,
    bottomMargin=0.6*inch
).build(story)

print("\nREPORTS GENERATED SUCCESSFULLY")
print(docx_path)
print(pdf_path)
