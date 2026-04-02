# ☁️ Cloud Logging and Threat Monitoring System (AWS)

## 📌 Project Overview

This project implements a **real-time cloud-based security monitoring system** using AWS services.
It detects suspicious activities such as **failed SSH login attempts** and triggers alerts to enhance system security.

The system integrates **AWS CloudWatch, EC2, SNS, and a Flask dashboard** to provide complete visibility into security events.

---

## 🧠 Architecture

* **AWS EC2** → Target system (logs generated)
* **CloudWatch Agent** → Collects logs from EC2
* **CloudWatch Logs & Metrics** → Stores and analyzes logs
* **CloudWatch Alarms** → Detects suspicious activity
* **SNS (Simple Notification Service)** → Sends alerts via email
* **Flask Dashboard** → Displays logs and alarm status

---

## ⚙️ Features

* 🔍 Real-time log monitoring
* 🚨 Detection of failed SSH login attempts
* 📊 Custom metrics for security events
* 🔔 Automatic alert system using CloudWatch Alarms
* 📧 Email notifications using SNS
* 🌐 Web dashboard hosted on EC2
* 🖥️ Visualization of logs and alerts

---

## 🛠️ Technologies Used

* AWS EC2
* AWS CloudWatch
* AWS SNS
* Python (Flask, Boto3)
* HTML, Bootstrap
* Linux (Log monitoring)

---

## 🚀 Deployment (Hosted on AWS EC2)

The application is deployed on an AWS EC2 instance.

⚠️ Note: Instance was stopped to avoid charges.

---

## 🔍 Detection Logic

* Logs monitored from:

  ```
  /var/log/secure
  ```
* Pattern used for detecting failed SSH attempts:

  ```
  [preauth]
  ```
* Alert condition:

  * More than 3 failed SSH login attempts within 5 minutes

---

## 📊 Dashboard Features

* Alarm status (OK / ALARM)
* Failed SSH login attempts
* Recent system logs
* Security event tracking

---

## 📁 Project Structure

```
cloud-threat-monitoring/
│── app/
│     ├── app.py
│     ├── requirements.txt
│     ├── templates/
│           ├── dashboard.html
│── screenshots/
│── report/
│     ├── Report.pdf
│── README.md
```


## 🎥 Video Demonstration

Watch the full project demo here:
👉 [Demo Video](https://drive.google.com/file/d/1eEM2QpgJaQeWYoSfp8QyUZFPFXReuy76/view?usp=sharing)

---

## 📌 Key Learnings

* Cloud security monitoring using AWS
* Log analysis and threat detection
* Real-time alerting systems
* Building dashboards using Flask
* Integration of AWS services with Python

---

## 🚨 Security Insights

* Identified failed SSH attempts from external IPs
* Demonstrated real-time threat detection
* Highlighted importance of monitoring and alert systems

---

## ⚠️ Disclaimer

This project was developed for **educational purposes only** in a controlled environment.
Do not use these techniques on unauthorized systems.

---

