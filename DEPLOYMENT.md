# Deployment Guide

This guide will help you deploy the AI Voice Bot to various hosting platforms.

## Quick Deployment Options

### 1. Heroku (Recommended for beginners)

1. **Create a Heroku account** at [heroku.com](https://heroku.com)

2. **Install Heroku CLI** and login:
   ```bash
   heroku login
   ```

3. **Create a new Heroku app**:
   ```bash
   heroku create your-voice-bot-name
   ```

4. **Add your OpenAI API key**:
   ```bash
   heroku config:set OPENAI_API_KEY=your_api_key_here
   ```

5. **Deploy the app**:
   ```bash
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

6. **Open your app**:
   ```bash
   heroku open
   ```

### 2. Railway

1. **Go to [railway.app](https://railway.app)** and sign up
2. **Connect your GitHub repository**
3. **Add environment variable**:
   - Key: `OPENAI_API_KEY`
   - Value: Your OpenAI API key
4. **Deploy automatically** - Railway will detect Python and deploy

### 3. Render

1. **Go to [render.com](https://render.com)** and sign up
2. **Create a new Web Service**
3. **Connect your repository**
4. **Configure**:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python main.py`
   - Add environment variable: `OPENAI_API_KEY`

### 4. PythonAnywhere

1. **Sign up at [pythonanywhere.com](https://pythonanywhere.com)**
2. **Upload your files** via the Files tab
3. **Create a new web app**:
   - Choose Flask
   - Set the path to your `main.py`
4. **Set environment variables** in the WSGI file
5. **Reload the web app**

## Production Considerations

### Environment Variables
Make sure to set these in your hosting platform:
- `OPENAI_API_KEY`: Your OpenAI API key
- `FLASK_ENV`: Set to `production` for production deployments

### Security
- Never commit your API keys to version control
- Use environment variables for sensitive data
- Consider adding rate limiting for production use

### Performance
- The current setup uses Flask's development server
- For production, consider using Gunicorn:
  ```bash
  pip install gunicorn
  gunicorn -w 4 -b 0.0.0.0:5000 main:app
  ```

### HTTPS
Most hosting platforms provide HTTPS automatically. If not, consider using a reverse proxy like Nginx.

## Local Testing

Before deploying, test locally:

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your API key**:
   ```bash
   # Windows
   set OPENAI_API_KEY=your_key_here
   
   # macOS/Linux
   export OPENAI_API_KEY=your_key_here
   ```

3. **Run the app**:
   ```bash
   python main.py
   ```

4. **Test in browser**: http://localhost:5000

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Make sure all dependencies are installed
2. **API Key Error**: Verify your OpenAI API key is set correctly
3. **Port already in use**: Change the port in `main.py` or kill the process using that port

### Debug Mode
For development, the app runs in debug mode. For production, set:
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

## Monitoring

Consider adding logging for production:
```python
import logging
logging.basicConfig(level=logging.INFO)
```

## Cost Considerations

- **OpenAI API**: Costs depend on usage (typically $0.002 per 1K tokens)
- **Hosting**: Most platforms offer free tiers for small applications
- **Bandwidth**: Usually included in hosting plans

## Support

If you encounter issues:
1. Check the hosting platform's logs
2. Verify all environment variables are set
3. Test locally first
4. Check the browser console for frontend errors 