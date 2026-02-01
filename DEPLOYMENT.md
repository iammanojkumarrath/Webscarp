# 🚀 Deployment Guide

This guide explains how to deploy the Nike Products web application to various free hosting platforms.

## Prerequisites

Before deploying:
1. ✅ Scraper has run successfully
2. ✅ Data uploaded to Supabase
3. ✅ Web app tested locally
4. ✅ `.env` file configured with Supabase credentials

## Option 1: Deploy to Render

### Steps:

1. **Create Render account**
   - Go to https://render.com/
   - Sign up with GitHub

2. **Prepare repository**
   - Push your code to GitHub
   - Make sure `requirements.txt` is in root directory

3. **Create Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: `nike-products-scraper`
     - **Environment**: Python
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app`
     - **Instance Type**: Free

4. **Add environment variables**
   - Go to Environment tab
   - Add:
     - `SUPABASE_URL`: Your Supabase URL
     - `SUPABASE_KEY`: Your Supabase anon key

5. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment to complete
   - Access your app at: `https://nike-products-scraper.onrender.com`

### Additional Requirements

Add `gunicorn` to `requirements.txt`:
```
gunicorn==21.2.0
```

## Option 2: Deploy to Railway

### Steps:

1. **Create Railway account**
   - Go to https://railway.app/
   - Sign up with GitHub

2. **Create new project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Configure service**
   - Railway auto-detects Python
   - Set start command: `python app.py`

4. **Add environment variables**
   - Go to Variables tab
   - Add:
     - `SUPABASE_URL`: Your Supabase URL
     - `SUPABASE_KEY`: Your Supabase anon key

5. **Deploy**
   - Railway automatically deploys
   - Access your app from provided URL

## Option 3: Deploy to Replit

### Steps:

1. **Create Replit account**
   - Go to https://replit.com/
   - Sign up

2. **Import from GitHub**
   - Click "+ Create Repl"
   - Select "Import from GitHub"
   - Enter your repository URL

3. **Configure Secrets**
   - Click "Tools" → "Secrets"
   - Add:
     - `SUPABASE_URL`: Your Supabase URL
     - `SUPABASE_KEY`: Your Supabase anon key

4. **Run**
   - Click "Run" button
   - Replit will install dependencies and start app
   - Access via provided Replit URL

5. **Keep alive** (optional)
   - Use UptimeRobot to ping your app
   - Prevents app from sleeping

## Option 4: PythonAnywhere

### Steps:

1. **Create PythonAnywhere account**
   - Go to https://www.pythonanywhere.com/
   - Sign up for free account

2. **Upload code**
   - Use "Files" tab to upload your project
   - Or clone from GitHub using bash console

3. **Create virtual environment**
```bash
mkvirtualenv --python=/usr/bin/python3.10 myenv
pip install -r requirements.txt
```

4. **Configure Web App**
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose "Manual configuration"
   - Select Python version

5. **WSGI configuration**
Edit `/var/www/yourusername_pythonanywhere_com_wsgi.py`:
```python
import sys
import os

# Add your project directory
path = '/home/yourusername/nike-scraper'
if path not in sys.path:
    sys.path.append(path)

# Load environment variables
from dotenv import load_dotenv
load_dotenv(os.path.join(path, '.env'))

from app import app as application
```

6. **Set environment variables**
   - Use `.env` file in project directory
   - Or set in WSGI file directly

7. **Reload**
   - Click "Reload" button
   - Access at: `https://yourusername.pythonanywhere.com`

## Production Configuration

### Security Best Practices

1. **Use production WSGI server**
   - Don't use Flask development server
   - Use Gunicorn or uWSGI

2. **Secure environment variables**
   - Never commit `.env` to git
   - Use platform's secrets management

3. **Enable HTTPS**
   - Most platforms provide HTTPS by default
   - Force HTTPS in production

4. **Set Flask to production mode**
```python
app.config['DEBUG'] = False
app.config['ENV'] = 'production'
```

### Performance Optimization

1. **Database connection pooling**
   - Supabase handles this automatically

2. **Caching**
   - Add Flask-Caching for frequently accessed data

3. **Rate limiting**
   - Add Flask-Limiter to prevent abuse

### Monitoring

1. **Error tracking**
   - Use Sentry for error monitoring
   - Add logging

2. **Uptime monitoring**
   - Use UptimeRobot (free)
   - Use Pingdom

## Environment Variables Reference

Required environment variables for deployment:

```bash
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
FLASK_ENV=production  # Optional, for production
SECRET_KEY=your-secret-key  # Optional, for sessions
```

## Troubleshooting Deployment

### Build Failures

**Issue**: Requirements installation fails
```bash
# Solution: Lock versions in requirements.txt
pip freeze > requirements.txt
```

**Issue**: Port binding error
```python
# Solution: Use PORT from environment
port = int(os.environ.get('PORT', 5000))
app.run(host='0.0.0.0', port=port)
```

### Runtime Errors

**Issue**: Supabase connection fails
- Verify environment variables are set correctly
- Check Supabase project is active
- Test connection locally first

**Issue**: Templates not found
- Ensure `templates/` directory is included in repo
- Check file paths are relative

### Performance Issues

**Issue**: App is slow
- Enable caching
- Optimize database queries
- Use pagination (already implemented)

**Issue**: Free tier limitations
- Render: 512MB RAM, sleeps after inactivity
- Railway: 500 hours/month, 512MB RAM
- Replit: Limited always-on time
- PythonAnywhere: 100 seconds CPU time/day

## Custom Domain (Optional)

Most platforms support custom domains on free tier:

1. **Get a domain**
   - Use Freenom (free domains)
   - Or buy from Namecheap, GoDaddy, etc.

2. **Configure DNS**
   - Add CNAME record pointing to platform URL
   - Follow platform-specific instructions

3. **Enable HTTPS**
   - Platforms provide automatic SSL
   - Or use Cloudflare (free)

## Continuous Deployment

Set up automatic deployment on git push:

1. **Connect repository**
   - Most platforms support GitHub integration

2. **Enable auto-deploy**
   - Deploy on push to main branch

3. **Add CI/CD** (optional)
   - GitHub Actions for testing
   - Pre-deployment checks

## Scaling Considerations

For production use with high traffic:

1. **Upgrade to paid tier**
   - More CPU/RAM
   - No sleep time
   - Better performance

2. **Use CDN**
   - Cloudflare for static assets
   - Reduce server load

3. **Database optimization**
   - Add database indexes (already done)
   - Use connection pooling
   - Cache frequent queries

4. **Load balancing**
   - Use multiple instances
   - Horizontal scaling

## Cost Comparison

### Free Tier Limits:

| Platform | RAM | CPU | Storage | Bandwidth | Limitations |
|----------|-----|-----|---------|-----------|-------------|
| Render | 512MB | Shared | 1GB | 100GB/mo | Sleeps after inactivity |
| Railway | 512MB | Shared | 1GB | 100GB/mo | 500 hours/month |
| Replit | 512MB | Shared | 500MB | Limited | Limited uptime |
| PythonAnywhere | 512MB | 100s/day | 512MB | Limited | CPU quota |

### Recommended Platform:

- **For testing**: Replit (easiest setup)
- **For demo**: Render (good uptime, auto-wake)
- **For production**: Railway (best performance/limits)
- **For simple apps**: PythonAnywhere (stable, reliable)

## Support

For deployment issues:
- Check platform documentation
- Review error logs on platform
- Test locally first
- Verify all environment variables

---

**Happy Deploying! 🚀**
