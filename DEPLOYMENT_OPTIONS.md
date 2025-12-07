# 🚀 Deployment Options Guide

**Can I use cPanel?**
**Short Answer: No.**
**Why?** cPanel is designed for PHP websites (like WordPress). It is **not suitable** for modern AI/ML applications for several reasons:
1.  **No Docker Support**: Most cPanel hosts do not allow you to run Docker containers.
2.  **No Vector DB Support**: You cannot easily run Qdrant (the database) on shared hosting.
3.  **Performance**: ML models require dedicated RAM (Memory). Shared hosting will kill your process if it uses too much memory.
4.  **WebSockets**: Streamlit uses WebSockets, which are often blocked or slow on cPanel.

---

## ✅ Option 1: The "Professional" Way (VPS)
**Best for**: Portfolios, Demos, Full Control.
**Cost**: ~$5 - $10 / month.
**Providers**: DigitalOcean, AWS Lightsail, Linode, Vultr.

### How to do it:
1.  **Rent a Server**: Get a "Droplet" (DigitalOcean) or "EC2 Instance" (AWS) with **Ubuntu** and at least **2GB RAM**.
2.  **SSH into it**: `ssh root@your-server-ip`
3.  **Install Docker**:
    ```bash
    apt update
    apt install docker.io docker-compose
    ```
4.  **Clone & Run**:
    ```bash
    git clone https://github.com/your-username/guardian_ai.git
    cd guardian_ai
    # Create your .env file with the API key
    nano .env
    # Run it!
    docker-compose up -d
    ```
5.  **Result**: Your app is live at `http://your-server-ip:8501`.

---

## ✅ Option 2: The "Easy" Way (PaaS)
**Best for**: Quick setup, no server management.
**Cost**: Free tier (might be slow) or ~$7/month.
**Providers**: Railway.app, Render.com.

### How to do it:
1.  Push your code to **GitHub**.
2.  Sign up for **Railway.app** (easiest for Docker).
3.  Click "New Project" -> "Deploy from GitHub Repo".
4.  Railway will detect the `Dockerfile` and build it.
5.  **Note**: You might need to configure Qdrant separately or use Railway's template for it.

---

## 📹 Option 3: The "Free" Way (Video Demo)
**Best for**: LinkedIn, Resumes, sending to Recruiters.
**Cost**: Free.

If you don't want to pay for a server, **record a video**.
1.  Run the app locally on your laptop.
2.  Use **Loom** or **OBS Studio** to record your screen.
3.  Walk through a fraud case:
    *   "Here I am loading a transaction..."
    *   "The AI analyzes it..."
    *   "Here is the report..."
4.  Post the video on LinkedIn/YouTube and link it in your resume.
**Recruiters actually prefer this** because they don't have to click around and figure it out themselves.
