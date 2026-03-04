# Deployment Guides

## Option 1: Render (Recommended - Free Tier Available)

### Backend Deployment
1. Push your code to GitHub
2. Go to [render.com](https://render.com)
3. Click "New" → "Web Service"
4. Connect your GitHub repository
5. Use the provided `render.yaml` for automatic setup
6. Or manually configure:
   - **Name**: socialmedia-api
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn -w 4 -b 0.0.0.0:$PORT run:app`
   - **Environment Variables**:
     - `FLASK_ENV`: production
     - `SECRET_KEY`: (generate strong key)
     - `DATABASE_URL`: PostgreSQL connection string

### PostgreSQL Database on Render
1. In Render dashboard, click "New" → "PostgreSQL"
2. Connect to your backend web service
3. Copy the internal connection string to `DATABASE_URL`

### Frontend Deployment
1. Build the frontend: `cd frontend && npm run build`
2. The production build is in `frontend/build/`
3. Deploy to Vercel (see Option 2) or use Render Static Site

**Render Static Site Setup**:
1. Click "New" → "Static Site"
2. Connect GitHub repo
3. **Build Command**: `cd frontend && npm run build`
4. **Publish Directory**: `frontend/build`
5. **Environment Variables**:
   - `REACT_APP_API_URL`: Your Render API URL (e.g., https://socialmedia-api.onrender.com)

---

## Option 2: Vercel for Frontend (Recommended)

### Setup
1. Go to [vercel.com](https://vercel.com)
2. Connect your GitHub repository
3. Select the `frontend` folder as root
4. Add environment variable:
   - `REACT_APP_API_URL`: Your backend URL
5. Deploy!

Vercel automatically:
- Builds your React app
- Optimizes for production
- Provides global CDN
- Supports automatic deployments on git push

---

## Option 3: Railway (Newer, Free Tier)

### Backend on Railway
1. Go to [railway.app](https://railway.app)
2. Connect GitHub
3. Select repository
4. Configure:
   - **Root Directory**: backend
   - **Start Command**: `gunicorn -w 4 -b 0.0.0.0:$PORT run:app`
5. Add PostgreSQL plugin
6. Deploy

### Frontend on Railway
1. Add new service
2. Configure:
   - **Root Directory**: frontend
   - **Build Command**: `npm run build`
   - **Start Command**: `npm start`

---

## Option 4: Docker + Heroku (Deprecated but still works)

### Setup
1. Initialize git: `git init`
2. Create Heroku app: `heroku create your-app-name`
3. Set buildpacks:
   ```bash
   heroku buildpacks:add heroku/python --index 1
   heroku buildpacks:add heroku/nodejs --index 2
   ```
4. Deploy: `git push heroku main`

---

## Option 5: AWS (More Complex but Most Control)

### Elastic Beanstalk (Backend)
1. Install AWS CLI: `pip install awsebcli`
2. Initialize: `eb init -p python-3.11 socialmedia-api`
3. Create environment: `eb create production`
4. Deploy: `eb deploy`

### S3 + CloudFront (Frontend)
1. Create S3 bucket
2. Build frontend: `npm run build`
3. Upload `build/` to S3
4. Configure CloudFront distribution
5. Set CORS and environment variables

---

## Environment Variables to Set

### Backend
```env
FLASK_ENV=production
SECRET_KEY=<generate-strong-key>
DATABASE_URL=<postgresql-connection-string>
```

### Frontend
```env
REACT_APP_API_URL=<your-backend-url>
```

---

## Pre-Deployment Checklist

- [ ] Update `REACT_APP_API_URL` in frontend for production API
- [ ] Set strong `SECRET_KEY` in backend
- [ ] Configure PostgreSQL database
- [ ] Update CORS allowed origins in backend
- [ ] Test locally: `npm run build` and `python run.py`
- [ ] Add error logging and monitoring
- [ ] Enable HTTPS
- [ ] Set up automated backups for database
- [ ] Configure environment variables on hosting platform
- [ ] Test deployed app thoroughly

---

## Recommended Deployment Architecture

```
┌─────────────────────────────────────────┐
│           Vercel (Frontend)             │
│  - React production build               │
│  - Global CDN                           │
│  - Auto git deployments                 │
│  - Custom domain support                │
└────────────┬────────────────────────────┘
             │
             │ API calls to
             ▼
┌─────────────────────────────────────────┐
│        Render (Backend API)             │
│  - Gunicorn + Flask                     │
│  - PostgreSQL database                  │
│  - Auto git deployments                 │
│  - SSL included                         │
└─────────────────────────────────────────┘
```

---

## Monitoring & Maintenance

1. **Error Tracking**: Add Sentry integration
2. **Performance**: Use New Relic or DataDog
3. **Database**: Monitor with hosted provider tools
4. **Logs**: Stream logs from Render/Railway dashboards
5. **Automated Backups**: Enable for PostgreSQL

---

## Cost Estimate

**Render (Free Tier)**:
- API: Free (with limitations)
- Database: Free PostgreSQL (500MB)
- Frontend Static: Free

**Vercel (Hobby)**:
- Frontend: Free
- Custom domain: Free

**Total**: $0/month (free tier) → $20-50/month (production)

---

## Post-Deployment

After deployment:
1. Test all API endpoints
2. Check frontend connectivity
3. Test authentication flow
4. Monitor error logs
5. Set up automated alerts
6. Plan scaling strategy
