# 🌐 Uptime Monitoring Service using Flask & APScheduler

## 📖 Overview
The **Uptime Monitoring Service** is a lightweight DevOps-based web application built using **Python Flask**.  
It periodically checks website availability (uptime), response times, and displays results in a simple dashboard.

---

## 🚀 Features
- Monitor multiple websites automatically.
- Background checks every 30 seconds using **APScheduler**.
- View live results through a **Flask web UI**.
- Add or remove URLs dynamically via REST API.
- Stores uptime and response data in `status.json`.
- Easy configuration through `config.json`.

---

## 🧱 Tech Stack
- **Backend:** Flask, APScheduler, Python
- **Frontend:** HTML, CSS, JavaScript
- **Storage:** JSON files
- **DevOps Concepts:** Monitoring, Automation, Scheduling

---

## ⚙️ Installation & Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/uptime-monitor.git
cd uptime-monitor

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
