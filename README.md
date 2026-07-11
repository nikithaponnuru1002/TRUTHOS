# TruthOS: An Agentic AI-Based Digital Trust Verification System

## Overview

TruthOS is an AI-powered Digital Trust Verification System that analyzes digital content and generates explainable Trust Reports. It uses an 8-agent AI pipeline powered by Google Gemini to provide deep content analysis, claim extraction, risk assessment, and actionable recommendations.

## Features

- **Multi-format Input**: Text, Website URLs, Images, PDFs, Screenshots
- **8-Agent AI Pipeline**: Sequential AI agents for comprehensive analysis
- **Trust Score**: 0-100 score with confidence level and breakdown
- **Claim Extraction**: Identifies and categorizes all claims in content
- **Risk Assessment**: Misinformation, manipulation, and reliability analysis
- **Professional Reports**: Downloadable JSON trust reports
- **Dashboard Analytics**: Visual charts and statistics
- **History Tracking**: Persistent storage of all analyses
- **Modern UI**: Dark theme with glassmorphism design

## Installation

### Prerequisites

- Python 3.13+
- Google Gemini API Key

### Setup

1. Clone or download the project:

```bash
cd TruthOS
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure environment variables:

```bash
# Edit .env file
GEMINI_API_KEY=your_api_key_here
```

Get your API key from: https://aistudio.google.com/apikey

4. Run the application:

```bash
streamlit run app.py
```

## Dependencies

| Library | Purpose |
|---------|---------|
| streamlit | Frontend framework |
| google-generativeai | Gemini API integration |
| python-dotenv | Environment variable management |
| Pillow | Image processing |
| PyPDF2 | PDF text extraction |
| requests | HTTP requests for URL fetching |
| beautifulsoup4 | HTML parsing |
| plotly | Interactive charts |
| pandas | Data manipulation |

## Folder Structure

```
TruthOS/
├── app.py                  # Main application entry point
├── frontend.py             # Streamlit UI components
├── backend.py              # AI agents and backend logic
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API key)
├── README.md               # Project documentation
├── uploads/                # Uploaded files storage
├── reports/                # Generated trust reports
├── history/                # Analysis history (JSON)
└── assets/                 # Static assets
```

## Architecture

### Agent Pipeline

TruthOS uses 8 specialized AI agents that execute sequentially:

```
Input → [Input Understanding] → [Content Analysis] → [Claim Extraction]
     → [Risk Analysis] → [Reasoning] → [Trust Score]
     → [Recommendation] → [Report Generation] → Output
```

### Agent Descriptions

| Agent | Purpose |
|-------|---------|
| Input Understanding | Categorizes content, detects language, identifies topics |
| Content Analysis | Evaluates writing quality, bias, factual claims |
| Claim Extraction | Identifies and categorizes all claims |
| Risk Assessment | Assesses misinformation and manipulation risks |
| Reasoning | Provides trustworthiness reasoning and key factors |
| Trust Score | Calculates 0-100 trust score with confidence |
| Recommendation | Generates actionable verification steps |
| Report Generation | Creates comprehensive trust report |

### Data Flow

1. User provides content (text/URL/image/PDF)
2. Content is preprocessed and passed to Agent 1
3. Each agent processes input and passes output to next
4. Final agent generates comprehensive report
5. Report is saved to `reports/` and logged to `history/`
6. Results are displayed with interactive visualizations

## How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Set your API key in .env
# GEMINI_API_KEY=your_key

# Start the application
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## Screenshots

### Home Page
![Home](assets/home.png)

### Analyze Content
![Analyze](assets/analyze.png)

### Trust Report
![Report](assets/report.png)

### Dashboard
![Dashboard](assets/dashboard.png)

## Future Scope

- Real-time fact-checking browser extension
- Multi-language support with translation
- API endpoint for programmatic access
- Blockchain-based report verification
- Collaborative verification workflows
- Machine learning model fine-tuning
- Social media integration
- Email verification service
- Batch analysis support
- Export to PDF reports

## License

MIT License - See LICENSE file for details

## Acknowledgments

- Google Gemini API for AI capabilities
- Streamlit for the web framework
- The open-source community for amazing tools
