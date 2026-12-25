# MSP NOC Operations Improvement Lab

**Network and Windows Infrastructure Automation & Remediation Platform**

![Status](https://img.shields.io/badge/Status-In_Development-yellow)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![PowerShell](https://img.shields.io/badge/PowerShell-7-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)

## Overview

This is a simulated, multi-customer MSP operations platform designed to demonstrate how infrastructure automation, standardized diagnostics, controlled remediation, and incident management can improve NOC/infrastructure workflows.

The project explores ways to reduce repetitive troubleshooting, improve incident response, and complement existing MSP tools such as ConnectWise RMM and Auvik.

## Professional Background

This project is inspired by my experience working as a NOC Technician at a Managed Service Provider (MSP).

I work with customer networks, Windows infrastructure, and endpoint environments across a large client base supporting hundreds of customers and thousands of endpoints. My experience with infrastructure troubleshooting, monitoring alerts, and high-priority incidents motivates this project.

## Core Features

- Automated event processing and incident classification
- Incident prioritization and management
- Windows and network infrastructure diagnostics
- Controlled PowerShell remediation
- Remediation verification and audit logging
- Technician operations dashboard
- Management reporting and operational metrics

## Simulated Environment

The initial environment includes six fictional MSP customers:

| Customer | Primary Incident | Priority |
|---|---|:---:|
| Northstar Accounting | File service failure | P1 |
| Meridian Retail | Network connectivity outage | P1 |
| Summit Legal Group | DNS resolution failure | P2 |
| Westbridge Manufacturing | Network latency and packet loss | P2 |
| Clearview Insurance | High disk utilization | P3 |
| Oakridge Consulting | Print Spooler failure | P3 |

## Technology Stack

- **Python** – Application logic and automation
- **PowerShell** – Windows diagnostics and remediation
- **Streamlit** – Technician interface and management dashboard
- **SQLite** – Local data storage
- **Pandas** – Data processing
- **Plotly** – Data visualization
- **Pytest** – Automated testing
- **Git & GitHub** – Version control

## Safety & Scope

All customers, devices, incidents, and infrastructure events are fictional.

The project operates locally and does not connect to employer production systems or use real customer data. Remediation will initially operate in simulation mode, with controlled execution limited to explicitly authorized lab systems.
