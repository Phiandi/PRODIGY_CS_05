# 🌐 Network Packet Sniffer/Analyzer (Python)
A network packet sniffer built in Python as part of **Task 05** of the **Prodigy InfoTech Cybersecurity Internship**.

> **Disclaimer:** This project was created for educational purposes to understand network protocols and packet analysis in Python. It is intended to be used only on networks you own or have explicit permission to monitor.

## 📌 Project Overview
This project captures live network packets and displays key information about each one: source IP address, destination IP address, protocol, and payload data. It helped me learn how packets travel across a network and how tools like Wireshark work under the hood.

## 🚀 Features
* Captures live network traffic in real time.
* Displays source and destination IP addresses.
* Identifies protocol type (TCP, UDP, ICMP, or other).
* Displays payload data when present.
* Menu-driven: choose how many packets to capture, or quit anytime.
* Handles invalid input without crashing.

## 🛠️ Built With
* **Python 3**
* **Scapy** library
* **Npcap** (Windows packet capture driver)

## 📂 Project Structure
```text
packet_sniffer/
│── sniffer.py        # Main Python program
│── README.md         # Project documentation
```

## ▶️ How to Run
1. Clone this repository.
2. Install Npcap (Windows only): https://npcap.com/
3. Install the required library:
```bash
   pip install scapy
```
4. Run the program **as administrator**:
```bash
   py sniffer.py
```
5. Enter how many packets to capture, or type `q` to quit.

## 📚 What I Learned
Working on this project helped me understand:
* How network packets are structured (IP layer, protocols, payload).
* Using Scapy to capture and inspect live traffic.
* Reading protocol numbers and mapping them to names.
* Dictionaries and lookup tables in Python.
* Handling permissions issues on Windows when working with raw network access.
* Basic cybersecurity concepts behind packet sniffing and network monitoring.

## 👨‍💻 Author
**Mohau Klas Phiandi**
BSc Mathematical Sciences (Computer Science) Graduate | Cybersecurity Enthusiast
GitHub: **Phiandi**
