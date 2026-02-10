# Cloud-Native Task Manager API 🚀

A robust, containerized REST API built with **Python Flask** and **Docker**. This project demonstrates modern DevOps practices, including microservices architecture, containerization, and API development.

It is designed to be **platform-independent**, meaning it runs identically on Windows, Linux, Mac, or any Cloud Server (AWS/Azure) without requiring manual environment setup.

---

## 📋 Features
* **RESTful API Architecture:** Standard HTTP methods (GET, POST) for data communication.
* **Dockerized Environment:** Fully isolated application using Docker containers.
* **JSON Response:** Returns structured data suitable for frontend or mobile app integration.
* **Health Checks:** Dedicated endpoints to verify system status.

---

## 🛠️ Tech Stack
* **Language:** Python 3.9
* **Framework:** Flask
* **Containerization:** Docker
* **Version Control:** Git

---

## ⚙️ Prerequisites
Before running this project, ensure you have the following installed:
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Must be running)
* [Git](https://git-scm.com/)

---

## 🚀 How to Run (The DevOps Way)

You do not need to install Python or any libraries manually. Docker handles everything.

### Step 1: Clone the Repository
Open your terminal (Command Prompt / PowerShell / Terminal) and run:
```bash
git clone [https://github.com/Rushi-1881/flask-devops-project.git](https://github.com/Rushi-1881/flask-devops-project.git)
cd flask-devops-project





## 📚 DevOps Command Reference (Cheat Sheet)
Here is a list of every command used in this project and its specific purpose in the DevOps workflow.

| Command | Category | Purpose |
| :--- | :--- | :--- |
| `pip install -r requirements.txt` | **Python** | Installs all necessary libraries (Flask) listed in the file. |
| `docker build -t task-manager .` | **Docker** | **Compiles** the code and OS into a portable Image. The `.` tells Docker to look in the current folder. |
| `docker run -p 5000:5000 task-manager` | **Docker** | **Starts** the container. Maps port 5000 of the laptop to port 5000 of the container. |
| `docker ps` | **Docker** | **Lists** all currently running containers (useful to check if the app crashed). |
| `docker stop $(docker ps -a -q)` | **Docker** | **Stops** all running containers instantly (Clean slate). |
| `git push -u origin main` | **Git** | Uploads code to GitHub and **triggers the CI/CD Pipeline** automatically. |
| `curl http://localhost:5000` | **Testing** | Sends a request to the API to check if it's alive (Health Check). |

---