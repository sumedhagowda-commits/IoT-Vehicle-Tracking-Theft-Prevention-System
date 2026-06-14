# 🚗 IoT Vehicle Tracking & Theft Prevention System (Virtual Simulation)

An IoT-inspired **Vehicle Tracking and Theft Prevention System** built using Python simulation.  
This project demonstrates real-world concepts like GPS tracking, geofencing, theft detection, cloud-style logging, and dashboard visualization — without requiring any hardware.

---

## 📌 Project Overview

This system simulates a smart vehicle tracking solution that:
* Tracks vehicle movement using simulated GPS coordinates
* Detects whether the vehicle is inside or outside a safe geofence
* Identifies potential theft scenarios
* Logs all movements into a CSV file
* Generates visual dashboards and PDF reports
* Provides Google Maps location links

---

## 🚨 Problem Statement

Vehicle theft and lack of real-time tracking are major issues in:
* Personal vehicle safety
* Logistics operations
* School transportation
* Delivery fleets

This project solves the problem using a software-based IoT simulation model.

---

## ⚙️ Features

* 📍 **GPS movement simulation** (normal, parked, stolen scenarios)
* 🧭 **Geofence boundary detection**
* 🚨 **Theft detection system**
* 📊 **Movement visualization dashboard** (Matplotlib)
* 🗂️ **CSV-based data logging**
* 📄 **Automatic PDF report generation**
* 🌐 **Google Maps integration links**
* 💻 **100% offline runnable** (no hardware required)

---

## 🏗️ Project Architecture

```text
GPS Simulation ──> Vehicle Movement Engine ──> Geofence Detection
                                                       │
PDF Report Generator <── Dashboard Generator <── Data Logger (CSV) <── Theft Detection Logic

```

---

## 🧰 Tech Stack

* **Language:** Python 3.x
* **Libraries:** Pandas, Matplotlib, ReportLab

---

## 📂 Project Structure

```text
IoT-Vehicle-Tracking-Theft-Prevention-System/
│
├── python_simulation/
│   ├── gps_simulator.py
│   ├── geofence.py
│   ├── theft_detector.py
│   ├── logger.py
│   └── report_generator.py
│
├── dashboard/
│   └── dashboard.py
│
├── data/
│   └── vehicle_history.csv
│
├── outputs/
│   ├── location_report.pdf
│   └── movement_graph.png
│
├── main.py
├── requirements.txt
└── README.md

```

---

## 🚀 How to Run

### 1. Clone the Repository

```bash
git clone [https://github.com/your-username/IoT-Vehicle-Tracking-Theft-Prevention-System.git](https://github.com/your-username/IoT-Vehicle-Tracking-Theft-Prevention-System.git)
cd IoT-Vehicle-Tracking-Theft-Prevention-System

```

### 2. Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Run the Project

```bash
python main.py

```

---

## 📊 Output Generated

After execution, the system generates:

* 📁 **CSV File:** `data/vehicle_history.csv`
* 📄 **PDF Report:** `outputs/location_report.pdf`
* 📈 **Dashboard Graph:** `outputs/movement_graph.png`

### 🧪 Simulation Scenarios

The system simulates 3 real-world cases:

* 🟢 **Normal Movement:** Vehicle moves inside safe zone.
* 🟡 **Parked Vehicle:** Vehicle remains stationary.
* 🔴 **Theft Scenario:** Vehicle moves outside geofence $\rightarrow$ Theft Alert triggered.

### 🧭 Geofence Logic

A circular safe zone is defined around a fixed location. If the vehicle moves outside this radius, the system triggers an alert.

---

## 📌 Sample Terminal Output

```text
Scenario: NORMAL
Status: SAFE
Distance: 0.12 km

Scenario: STOLEN
Status: THEFT ALERT
Distance: 3.45 km

```
---

## 🔮 Future Improvements

* Real GPS hardware integration (ESP32 + NEO-6M)
* Live cloud dashboard (ThingSpeak / Firebase)
* Mobile app integration
* SMS alert system (Twilio / GSM module)
* AI-based theft prediction
* Multi-vehicle fleet tracking

---

## 👨‍💻 Author

Sumedha N 


If you like this project, give it a ⭐ on GitHub!

---

## 📜 License

This project is for educational purposes only.

```

```