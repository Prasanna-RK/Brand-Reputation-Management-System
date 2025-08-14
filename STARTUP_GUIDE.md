# BRAMS - Brand Reputation Management System

## Quick Start Guide

### Method 1: Using the Batch File (Windows)
1. Double-click `start_brams.bat`
2. The BRAMS homepage will open in your browser
3. Click "Get Started" to access the analysis dashboard

### Method 2: Using the Python Script
1. Run: `python start_brams.py`
2. The BRAMS homepage will open in your browser
3. Click "Get Started" to access the analysis dashboard

### Method 3: Manual Start
1. Open `src/views/brams1.html` in your browser
2. In a terminal, navigate to the `src` folder
3. Run: `streamlit run app.py --server.port=8501`
4. Click "Get Started" on the homepage

## System Architecture

```
BRAMS/
├── start_brams.bat          # Windows startup script
├── start_brams.py           # Python startup script  
├── src/
│   ├── app.py              # Main Streamlit application
│   ├── views/
│   │   ├── brams1.html     # Landing page
│   │   └── home.html       # Additional page
│   ├── services/           # Core analysis services
│   ├── utils/              # Utility functions
│   └── config/             # Configuration files
└── requirements.txt        # Python dependencies
```

## How It Works

1. **Homepage (`brams1.html`)**: Beautiful landing page with company information
2. **Analysis Dashboard (`app.py`)**: Streamlit-powered analysis interface
3. **Integration**: "Get Started" button redirects to `http://localhost:8501`

## Features

- 🎯 Brand reputation monitoring
- 📊 Sentiment analysis across platforms
- 🔍 Crisis detection and alerts
- 📝 AI-powered response templates
- 📈 Comprehensive reporting with PDF export
- 🎨 Beautiful UI with brand logo integration

## Requirements

- Python 3.7+
- Web browser
- Internet connection for data scraping

## Troubleshooting

### Port Already in Use
If port 8501 is busy, the system will automatically find another port.

### Missing Dependencies
The startup scripts will automatically install missing Python packages.

### Browser Issues
If the homepage doesn't open automatically, navigate to `src/views/brams1.html` manually.

## Support

For technical support or questions, refer to the documentation in the `src` folder.
