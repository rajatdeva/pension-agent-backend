# Render.com Deployment Guide

## Quick Deployment Steps

1. **Push to GitHub** (if not already done):
   ```bash
   git add .
   git commit -m "Add Render deployment configuration"
   git push origin main
   ```

2. **Deploy on Render.com**:
   - Go to [render.com](https://render.com)
   - Click "New" → "Blueprint"
   - Connect your GitHub repository
   - Select this repository: `rajatdeva/document-processing-app`
   - Click "Connect"
   - Render will automatically use the `render.yaml` configuration

3. **Alternative Manual Deployment**:
   - Go to [render.com](https://render.com)
   - Click "New" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: `pension-agent-backend`
     - **Environment**: Python 3
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
     - **Plan**: Free

## Environment Variables to Set on Render

In the Render dashboard, set these environment variables:

- `ENVIRONMENT`: `production`
- `DEBUG`: `false`
- `PYTHON_VERSION`: `3.11.13`

## Expected URLs

Once deployed, your backend will be available at:
- **Main URL**: `https://pension-agent-backend.onrender.com`
- **Health Check**: `https://pension-agent-backend.onrender.com/health`
- **Plan Spec**: `https://pension-agent-backend.onrender.com/plans/calpers/2-at-62/spec`
- **API Docs**: `https://pension-agent-backend.onrender.com/docs`

## Frontend Configuration

Update your Lovable frontend environment variable:
```
VITE_API_BASE=https://pension-agent-backend.onrender.com
```

## Troubleshooting

1. **Build Fails**: Check that all dependencies are in `requirements.txt`
2. **Server Won't Start**: Ensure the start command matches: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
3. **CORS Errors**: The backend is configured to allow all origins for development
4. **500 Errors**: Check Render logs for detailed error messages