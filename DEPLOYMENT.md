# 🚀 Deployment Guide

Comprehensive guide for deploying your Real Estate Price Dashboard to various cloud platforms.

## Table of Contents

1. [Render Deployment](#render-deployment) ⭐ Recommended
2. [Heroku Deployment](#heroku-deployment)
3. [AWS Deployment](#aws-deployment)
4. [Google Cloud Deployment](#google-cloud-deployment)
5. [Docker Deployment](#docker-deployment)

---

## 🎯 Render Deployment (Recommended)

Render provides free hosting with automatic deployments from GitHub.

### Prerequisites
- GitHub account
- Render account (free): [https://render.com](https://render.com)

### Step-by-Step Deployment

#### 1. Prepare Repository

Ensure your GitHub repository has:
- ✅ `requirements.txt`
- ✅ `render.yaml`
- ✅ `Procfile`
- ✅ `app.py`

#### 2. Connect to Render

1. **Sign in** to [Render](https://render.com)
2. Click **New** → **Web Service**
3. **Connect your GitHub repository**:
   - Authorize Render to access your repositories
   - Select `Real_Estate_Price_Dashboard`

#### 3. Configure Service

Render will auto-detect settings from `render.yaml`. Verify:

- **Name**: `real-estate-dashboard`
- **Environment**: `Python 3`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn app:server --bind 0.0.0.0:$PORT`

#### 4. Environment Variables (Optional)

Add if needed:
```
PYTHON_VERSION=3.11.0
```

#### 5. Deploy

1. Click **Create Web Service**
2. Wait 3-5 minutes for build and deployment
3. Access your dashboard at: `https://your-app-name.onrender.com`

### Automatic Updates

Render automatically redeploys when you push to GitHub:

```bash
git add .
git commit -m "Update dashboard"
git push origin main
```

### Custom Domain (Optional)

1. Go to **Settings** → **Custom Domain**
2. Add your domain name
3. Update DNS records as instructed

---

## 🔷 Heroku Deployment

### Prerequisites
- Heroku account: [https://heroku.com](https://heroku.com)
- Heroku CLI installed

### Deployment Steps

#### 1. Install Heroku CLI

**Windows**:
```bash
# Download from: https://devcenter.heroku.com/articles/heroku-cli
```

**macOS**:
```bash
brew tap heroku/brew && brew install heroku
```

**Linux**:
```bash
curl https://cli-assets.heroku.com/install.sh | sh
```

#### 2. Login to Heroku

```bash
heroku login
```

#### 3. Create Heroku App

```bash
cd Real_Estate_Price_Dashboard
heroku create your-dashboard-name
```

#### 4. Deploy

```bash
git push heroku main
```

#### 5. Open Dashboard

```bash
heroku open
```

### View Logs

```bash
heroku logs --tail
```

---

## ☁️ AWS Deployment

Deploy to AWS Elastic Beanstalk.

### Prerequisites
- AWS account
- AWS CLI installed and configured

### Deployment Steps

#### 1. Install EB CLI

```bash
pip install awsebcli
```

#### 2. Initialize EB Application

```bash
eb init -p python-3.11 real-estate-dashboard --region us-east-1
```

#### 3. Create Environment

```bash
eb create production
```

#### 4. Deploy Updates

```bash
eb deploy
```

#### 5. Open Application

```bash
eb open
```

### Configuration File

Create `.ebextensions/python.config`:

```yaml
option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: app:server
  aws:elasticbeanstalk:application:environment:
    PYTHONPATH: "/var/app/current:$PYTHONPATH"
```

---

## 🌐 Google Cloud Deployment

Deploy to Google App Engine.

### Prerequisites
- Google Cloud account
- gcloud CLI installed

### Create `app.yaml`

```yaml
runtime: python311

instance_class: F2

env_variables:
  PYTHON_ENV: 'production'

handlers:
- url: /.*
  script: auto
  secure: always

entrypoint: gunicorn -b :$PORT app:server
```

### Deployment Steps

#### 1. Initialize GCloud

```bash
gcloud init
```

#### 2. Create Project

```bash
gcloud projects create real-estate-dashboard
gcloud config set project real-estate-dashboard
```

#### 3. Deploy

```bash
gcloud app deploy
```

#### 4. Open Dashboard

```bash
gcloud app browse
```

---

## 🐳 Docker Deployment

Containerize your application for any platform.

### Create Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Create data directory
RUN mkdir -p data

# Expose port
EXPOSE 8050

# Run application
CMD ["gunicorn", "app:server", "--bind", "0.0.0.0:8050", "--workers", "4"]
```

### Create `.dockerignore`

```
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/
.git/
.gitignore
*.md
.DS_Store
```

### Build and Run

#### Build Image

```bash
docker build -t real-estate-dashboard .
```

#### Run Container

```bash
docker run -p 8050:8050 -v $(pwd)/data:/app/data real-estate-dashboard
```

#### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  dashboard:
    build: .
    ports:
      - "8050:8050"
    volumes:
      - ./data:/app/data
    environment:
      - PYTHON_ENV=production
    restart: unless-stopped
```

Run with:
```bash
docker-compose up -d
```

### Deploy to Docker Hub

```bash
# Tag image
docker tag real-estate-dashboard yourusername/real-estate-dashboard:latest

# Push to Docker Hub
docker push yourusername/real-estate-dashboard:latest
```

---

## 📊 Post-Deployment Checklist

After deploying to any platform:

- [ ] Dashboard loads correctly
- [ ] All visualizations render properly
- [ ] Filters work as expected
- [ ] Data updates successfully
- [ ] No console errors
- [ ] Mobile responsive
- [ ] HTTPS enabled
- [ ] Custom domain configured (if applicable)
- [ ] Analytics added (optional)
- [ ] Error monitoring set up (optional)

---

## 🔐 Security Best Practices

### 1. Environment Variables

Never commit sensitive data. Use environment variables:

```python
# config.py
import os

SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-key')
DATABASE_URL = os.environ.get('DATABASE_URL')
```

### 2. HTTPS Only

Ensure your deployment platform enforces HTTPS.

### 3. Rate Limiting

Implement rate limiting for production:

```python
from flask_limiter import Limiter

limiter = Limiter(
    app,
    key_func=lambda: request.remote_addr,
    default_limits=["200 per day", "50 per hour"]
)
```

### 4. CORS Configuration

If exposing API endpoints:

```python
from flask_cors import CORS

CORS(app, resources={r"/api/*": {"origins": "https://yourdomain.com"}})
```

---

## 📈 Monitoring & Analytics

### Add Google Analytics

In `app.py`, add to layout:

```python
html.Script(
    src="https://www.googletagmanager.com/gtag/js?id=YOUR-GA-ID",
    async=True
)
```

### Error Tracking with Sentry

```bash
pip install sentry-sdk
```

```python
import sentry_sdk

sentry_sdk.init(
    dsn="YOUR-SENTRY-DSN",
    traces_sample_rate=1.0
)
```

### Application Monitoring

Use platform-specific tools:
- **Render**: Built-in metrics
- **Heroku**: Heroku Metrics
- **AWS**: CloudWatch
- **GCP**: Cloud Monitoring

---

## 🆘 Troubleshooting Deployment

### Common Issues

**Build Fails**
- Check `requirements.txt` for correct package versions
- Ensure Python version compatibility
- Review build logs for specific errors

**App Crashes on Startup**
- Verify `Procfile` or start command
- Check for missing environment variables
- Review application logs

**Static Files Not Loading**
- Verify assets folder structure
- Check CORS settings
- Ensure correct static file paths

**Database Connection Issues**
- Confirm database credentials
- Check network/firewall settings
- Verify database is running

### Platform-Specific Help

- **Render**: [https://render.com/docs](https://render.com/docs)
- **Heroku**: [https://devcenter.heroku.com](https://devcenter.heroku.com)
- **AWS**: [https://aws.amazon.com/documentation](https://aws.amazon.com/documentation)
- **GCP**: [https://cloud.google.com/docs](https://cloud.google.com/docs)

---

## 🎉 Success!

Your dashboard is now live! Share the URL with stakeholders and start analyzing real estate trends.

**Next Steps**:
- Monitor performance and usage
- Gather user feedback
- Iterate and improve
- Add new features

---

**Need Help?** Open an issue on [GitHub](https://github.com/Subhashisg/Real_Estate_Price_Dashboard/issues)

**Happy Deploying! 🚀**
