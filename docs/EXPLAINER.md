# TruthOS - Complete Beginner-Friendly Explainer

> **A Complete Guide for Absolute Beginners**
> This document explains everything about TruthOS from scratch — no programming knowledge required.

---

## Table of Contents

1. [What is TruthOS?](#1-what-is-truthos)
2. [The Problem TruthOS Solves](#2-the-problem-truthos-solves)
3. [How TruthOS Works (Simple Explanation)](#3-how-truthos-works-simple-explanation)
4. [The 8 AI Agents - Your Virtual Fact-Checking Team](#4-the-8-ai-agents---your-virtual-fact-checking-team)
5. [Step-by-Step Workflow](#5-step-by-step-workflow)
6. [What You Can Analyze](#6-what-you-can-analyze)
7. [Understanding the Trust Score](#7-understanding-the-trust-score)
8. [Understanding the Report](#8-understanding-the-report)
9. [The Technology Behind TruthOS](#9-the-technology-behind-truthos)
10. [Project Structure Explained](#10-project-structure-explained)
11. [How to Run TruthOS](#11-how-to-run-truthos)
12. [Real-World Examples](#12-real-world-examples)
13. [Frequently Asked Questions](#13-frequently-asked-questions)
14. [Glossary](#14-glossary)

---

## 1. What is TruthOS?

**TruthOS** is a smart computer program that acts like a **digital detective**. It checks if something you read on the internet (a news article, a social media post, a website, an image) is **trustworthy or fake**.

### Simple Analogy

Imagine you receive a letter claiming you won a lottery. Before believing it, you would:
- Check who sent it (Is the sender real?)
- Read the content carefully (Does it sound suspicious?)
- Look for red flags (Are there spelling mistakes? Does it pressure you to act fast?)

**TruthOS does exactly this, but for ANY digital content — using Artificial Intelligence (AI).**

### Key Facts

| Feature | What It Means |
|---------|---------------|
| **AI-Powered** | Uses Google's Gemini AI (a smart computer brain) to analyze content |
| **8 Specialized Agents** | 8 different AI experts work together like a team |
| **Trust Score** | Gives a simple number from 0 to 100 (higher = more trustworthy) |
| **Multiple Formats** | Can check text, websites, images, PDFs, and screenshots |
| **Professional Reports** | Creates detailed reports explaining why something is trustworthy or not |
| **Open Source** | Anyone can use and modify it for free |

---

## 2. The Problem TruthOS Solves

### The Fake News Crisis

The internet is filled with:
- **Fake news articles** that spread lies
- **Scam websites** that try to steal your money
- **Misleading social media posts** that manipulate opinions
- **Phishing emails** disguised as legitimate companies
- **Deepfake images** that show things that never happened
- **Misleading health/financial advice** that can be dangerous

### Why Is This a Problem?

1. **People can't tell real from fake** - Even smart people get tricked
2. **Too much content** - Millions of articles posted every day
3. **Sophisticated scams** - Fake websites look越来越 real
4. **Time consuming** - Checking every article manually takes hours
5. **Emotional manipulation** - Fake content uses fear, anger, and urgency

### How TruthOS Helps

TruthOS acts like a **personal fact-checking assistant** that:
- Reads and analyzes content in seconds
- Checks multiple trust signals simultaneously
- Gives you a clear **Trust Score** (0-100)
- Explains **WHY** it thinks something is trustworthy or not
- Provides **specific recommendations** on what to do next

---

## 3. How TruthOS Works (Simple Explanation)

### The Big Picture

```
You give TruthOS some content
        ↓
8 AI Experts analyze it one by one
        ↓
Each expert gives their opinion
        ↓
A scoring system calculates a Trust Score
        ↓
You get a detailed report
```

### Detailed Workflow (Step by Step)

**Step 1: You Submit Content**
You can paste text, enter a website URL, upload an image, or upload a PDF.

**Step 2: TruthOS Reads and Understands It**
The first AI agent reads your content and figures out:
- What type of content is this? (News? Opinion? Marketing?)
- What language is it written in?
- What topics does it cover?

**Step 3: Deep Content Analysis**
The second AI agent examines the writing quality:
- Is it well-written or full of errors?
- Does it show bias or emotion?
- Are there factual claims or just opinions?
- Are there sources and citations?

**Step 4: Claim Extraction**
The third AI agent pulls out every claim made in the content:
- "The stock market will crash tomorrow"
- "Drinking lemon water cures cancer"
- "Scientists discovered a new planet"
Each claim is categorized and assessed.

**Step 5: Risk Analysis**
The fourth AI agent looks for danger signs:
- Is there misinformation?
- Is there manipulation?
- Are the sources reliable?
- Is it trying to make you feel emotional?

**Step 6: Smart Reasoning**
The fifth AI agent combines all findings and explains:
- Why this content might be trustworthy
- Why it might not be trustworthy
- Key factors that affect credibility

**Step 7: Trust Score Calculation**
A special scoring engine (part AI, part math) calculates:
- A score from 0 to 100
- How confident the system is in its assessment
- The risk level (Critical, High, Medium, Low, Very Low)

**Step 8: Recommendations**
The seventh AI agent tells you:
- What you should do next
- How to verify the information yourself
- Which websites can help you fact-check

**Step 9: Report Generation**
The final AI agent creates a professional report with:
- Executive summary
- Detailed findings
- All claims identified
- Risk indicators
- Actionable recommendations

---

## 4. The 8 AI Agents - Your Virtual Fact-Checking Team

Think of TruthOS as having **8 different experts** sitting in a room, each with a special skill. They work **one after another** (not at the same time), and each one's work builds on the previous expert's findings.

### Agent 1: Input Understanding Agent

**Job:** First impression and categorization
**What it does:**
- Reads the content you submitted
- Determines if it's news, opinion, science, marketing, or social media
- Identifies the language
- Finds the main topics
- Makes initial credibility observations

**Example Output:**
```json
{
  "category": "news",
  "language": "English",
  "key_topics": ["economy", "stock market", "recession"],
  "credibility_indicators": ["uses data", "cites sources"]
}
```

---

### Agent 2: Content Analysis Agent

**Job:** Deep quality examination
**What it does:**
- Evaluates writing quality (high/medium/low)
- Measures emotional tone and bias
- Counts factual claims vs opinions
- Checks for citations and sources
- Looks for misinformation markers

**Example Output:**
```json
{
  "writing_quality": "high",
  "emotional_tone": "neutral",
  "bias_level": "low",
  "factual_claims_count": 5,
  "has_citations": true
}
```

---

### Agent 3: Claim Extraction Agent

**Job:** Find and categorize every claim
**What it does:**
- Pulls out every statement that can be fact-checked
- Classifies each claim (factual, statistical, opinion, etc.)
- Assesses if each claim is verifiable
- Estimates confidence that each claim is accurate

**Example Output:**
```json
{
  "claims": [
    {
      "text": "Unemployment rate dropped to 3.5%",
      "type": "statistical",
      "verifiability": "easily_verifiable",
      "accuracy_confidence": 0.9
    }
  ],
  "total_claims": 5,
  "verifiable_percentage": 80
}
```

---

### Agent 4: Risk Analysis Agent

**Job:** Identify dangers and threats
**What it does:**
- Assesses misinformation risk (low/medium/high/critical)
- Checks manipulation risk
- Evaluates source reliability
- Detects emotional manipulation
- Assigns an overall risk level

**Example Output:**
```json
{
  "misinformation_risk": "low",
  "manipulation_risk": "low",
  "overall_risk_level": "low",
  "risk_factors": []
}
```

---

### Agent 5: Reasoning Agent

**Job:** Connect the dots and explain
**What it does:**
- Combines all findings from previous agents
- Explains why content is trustworthy or not
- Lists key factors affecting credibility
- Provides caveats and considerations
- Makes an overall assessment

**Example Output:**
```json
{
  "trustworthiness_reasoning": "The article is well-sourced with official data...",
  "key_factors": ["Official statistics cited", "Known news outlet"],
  "overall_assessment": "Likely trustworthy"
}
```

---

### Agent 6: Gemini Evidence Agent (Trust Score Calculator)

**Job:** Gather all evidence and calculate the score
**What it does:**
- Extracts structured evidence from all previous analysis
- Checks if the domain is official
- Verifies the publisher
- Detects fake claims, clickbait, urgency tactics
- Identifies emotional manipulation
- Checks writing quality and bias

**Special Feature:** This agent uses a **Python scoring engine** (not AI) to calculate the final Trust Score using a precise mathematical formula.

---

### Agent 7: Recommendation Agent

**Job:** Tell you what to do next
**What it does:**
- Provides primary recommendation
- Lists specific action items
- Suggests verification steps
- Recommends fact-checking resources

**Example Output:**
```json
{
  "primary_recommendation": "Content appears trustworthy",
  "action_items": [
    "Verify claims on official government websites",
    "Cross-check with Reuters or AP News"
  ],
  "fact_check_resources": ["snopes.com", "factcheck.org"]
}
```

---

### Agent 8: Report Generation Agent

**Job:** Create the final professional report
**What it does:**
- Compiles everything into a structured report
- Writes executive summary
- Creates credibility factor analysis
- Identifies key findings
- Formats claims with verification status
- Includes risk indicators
- Provides final conclusion
- Adds disclaimer

---

## 5. Step-by-Step Workflow

Here's exactly what happens when you analyze content in TruthOS:

```
┌─────────────────────────────────────────────────────┐
│  USER ACTION                                        │
│  Submit content (text, URL, image, or PDF)         │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│  STEP 1: CONTENT PREPROCESSING                     │
│  - Extract text from PDF/image/URL                 │
│  - Save uploaded files                             │
│  - Prepare content for analysis                    │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│  STEP 2: LOCAL ANALYSIS (No AI needed)             │
│  - URL analysis (domain, HTTPS, SSL, etc.)         │
│  - Content pattern analysis (keywords, patterns)   │
│  - Detect scam/urgency/emotional words             │
│  - Check for clickbait patterns                    │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│  STEP 3: AI AGENT PIPELINE (8 agents)             │
│                                                     │
│  Agent 1: Input Understanding     → Category/Topic │
│      ↓                                              │
│  Agent 2: Content Analysis        → Quality/Bias   │
│      ↓                                              │
│  Agent 3: Claim Extraction        → All Claims     │
│      ↓                                              │
│  Agent 4: Risk Analysis           → Risk Level     │
│      ↓                                              │
│  Agent 5: Reasoning               → Explanation    │
│      ↓                                              │
│  Agent 6: Evidence Extraction     → Evidence Data  │
│      ↓                                              │
│  [Python Scoring Engine]          → Trust Score    │
│      ↓                                              │
│  Agent 7: Recommendations         → Action Items   │
│      ↓                                              │
│  Agent 8: Report Generation       → Full Report    │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│  STEP 4: REPORT SAVING                             │
│  - Save as JSON (machine-readable)                 │
│  - Save as Markdown (human-readable)               │
│  - Save as HTML (beautiful webpage format)         │
│  - Save as PDF (if library available)              │
│  - Save to database for history                    │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│  STEP 5: DISPLAY RESULTS                           │
│  - Show Trust Score gauge                          │
│  - Show risk level badge                           │
│  - Show detailed findings                          │
│  - Show claims with status                         │
│  - Show recommendations                            │
│  - Allow downloading reports                       │
└─────────────────────────────────────────────────────┘
```

---

## 6. What You Can Analyze

TruthOS can analyze 5 types of content:

### 1. Text
**What:** Any text you copy and paste
**Examples:**
- News articles
- Social media posts
- Email content
- Product descriptions
- Health advice claims

**How to use:** Simply paste the text into the text box.

---

### 2. Website URL
**What:** Any website address (link)
**Examples:**
- News article links
- Blog posts
- Product pages
- Government websites
- Social media profiles

**How to use:** Enter the full URL (like https://example.com/article)

**What TruthOS checks for URLs:**
- Is HTTPS enabled? (Secure connection)
- Is the domain trusted? (Known legitimate website)
- Is it a phishing domain? (Fake website trying to steal data)
- Is it a typosquat? (Look-alike domain like g00gle.com)
- Is it a shortened URL? (bit.ly, tinyurl, etc.)
- Are there suspicious redirects?
- Is the SSL certificate valid?
- Is there a known publisher?

---

### 3. Image
**What:** PNG, JPG, JPEG, GIF, or WebP images
**Examples:**
- Screenshots of articles
- Infographics
- Social media images
- Product images
- Memes

**How to use:** Upload the image file.

**What TruthOS checks for images:**
- Is there text in the image? (AI reads it)
- Does it look like a manipulated image?
- Is the source credible?

---

### 4. PDF Document
**What:** Any PDF file
**Examples:**
- Research papers
- Official documents
- Reports
- Academic papers
- Business reports

**How to use:** Upload the PDF file.

**What TruthOS does:**
- Extracts all text from the PDF
- Analyzes the content like text analysis
- Checks document structure and format

---

### 5. Screenshot
**What:** Screenshots of websites, apps, or social media
**Examples:**
- Screenshot of a news article
- Screenshot of a tweet
- Screenshot of a message
- Screenshot of a claim

**How to use:** Upload the screenshot image.

---

## 7. Understanding the Trust Score

The Trust Score is a number from **0 to 100** that tells you how trustworthy the content is.

### Score Ranges

| Score | Verdict | Risk Level | What It Means |
|-------|---------|------------|---------------|
| **95-100** | Highly Trustworthy | Very Low | Very likely to be true and reliable |
| **85-94** | Trustworthy | Low | Probably true, from a good source |
| **70-84** | Use With Caution | Medium | Some concerns, verify before sharing |
| **40-69** | Potentially Suspicious | High | Significant concerns, needs verification |
| **0-39** | Likely Scam | Critical | Very likely fake or dangerous |

### How the Score is Calculated

The score starts at **100** (perfect trust) and goes DOWN based on problems found:

**Negative Factors (Reduce Score):**
```
Starting Score: 100
├── Unknown domain: -10
├── No HTTPS: -20
├── No SSL certificate: -15
├── URL shortener: -15
├── IP-based URL: -20
├── Phishing domain: -25
├── Typosquatting: -30
├── Scam keywords found: -10 to -30
├── Urgency tactics: -8 to -20
├── Emotional manipulation: -8 to -20
├── Clickbait detected: -15
├── No citations: -8
├── Poor grammar: -8
├── Fake claims detected: -25
├── High bias: -15
├── High misinformation risk: -20
└── Low AI confidence: -5
```

**Positive Factors (Keep Score High):**
```
├── Trusted domain: +0 (no penalty)
├── HTTPS enabled: +0 (no penalty)
├── Valid SSL: +0 (no penalty)
├── Professional writing: +0 (no penalty)
├── Citations present: +0 (no penalty)
├── Formal structure: +0 (no penalty)
└── Comprehensive content: +0 (no penalty)
```

### Confidence Level

The confidence (0-100%) tells you how sure TruthOS is about its assessment:
- **High confidence (80-95%):** TruthOS is very sure
- **Medium confidence (50-79%):** TruthOS is somewhat sure
- **Low confidence (10-49%):** TruthOS is not very sure

**Factors that increase confidence:**
- More content to analyze (500+ words)
- More claims found
- Trusted domain
- Citations present

**Factors that decrease confidence:**
- Very little content (under 50 words)
- No claims found
- Unknown domain

---

## 8. Understanding the Report

TruthOS generates a comprehensive report with these sections:

### 1. Executive Summary
A 3-5 sentence overview of what was found.

**Example:**
> "The article reports on recent economic data with a trust score of 82/100. The content is from a recognized news outlet with proper citations. However, some claims require independent verification. Overall, the content appears credible but should be cross-checked."

### 2. Score Explanation
Detailed explanation of WHY the score was given.

**Example:**
> "The trust score of 82 was assigned because the content comes from a verified news source with HTTPS enabled. Positive factors include professional writing style and presence of citations. However, the score was reduced because the domain, while known, is not in the highest tier of trusted sources."

### 3. Credibility Factors
Five key areas assessed:
- **Source Credibility:** Is the website/publisher trustworthy?
- **Content Quality:** Is it well-written and consistent?
- **Evidence Available:** Are there sources and citations?
- **Manipulation Tactics:** Is it using fear, urgency, or emotion?
- **Overall Credibility:** Final assessment (Low/Medium/High)

### 4. Key Findings
Important discoveries about the content.

### 5. Claims Identified
Every factual claim found, with status:
- **Verified:** Confirmed true
- **Likely True:** Probably true based on evidence
- **Unverified:** Cannot confirm or deny
- **Suspicious:** Concerns identified
- **Likely False:** Probably untrue
- **False:** Confirmed false

### 6. Risk Indicators
Warning signs detected in the content.

### 7. Source Analysis
Details about the website/domain:
- Is it a trusted domain?
- Is HTTPS enabled?
- Is there a valid SSL certificate?
- Who is the publisher?

### 8. Content Analysis
What the content is about and its characteristics.

### 9. AI Reasoning
Detailed explanation from the AI analysts.

### 10. Recommendations
Specific actions you should take:
- Verify claims on official sources
- Cross-check with fact-checking websites
- Contact the claimed organization
- Use reverse image search

---

## 9. The Technology Behind TruthOS

### Programming Language: Python
Python is a popular programming language known for being easy to read and write. TruthOS is written entirely in Python.

### Web Framework: Streamlit
Streamlit is a tool that lets Python programmers create beautiful web applications without needing to know HTML, CSS, or JavaScript. TruthOS uses Streamlit for its user interface.

### AI Engine: Google Gemini
Google Gemini is Google's advanced AI model. TruthOS uses **Gemini 2.0 Flash** to power all 8 AI agents. The AI is what makes the analysis smart.

### Database: SQLite
SQLite is a simple database that stores all your analysis history. It's built into Python, so no separate database server is needed.

### Data Storage: JSON
JSON (JavaScript Object Notation) is a format for storing data. TruthOS saves reports as JSON files, making them easy to read and share.

### Additional Libraries

| Library | What It Does |
|---------|-------------|
| **PyPDF2** | Extracts text from PDF files |
| **BeautifulSoup** | Reads and parses website HTML |
| **Requests** | Makes HTTP requests to fetch URLs |
| **Plotly** | Creates interactive charts |
| **Pandas** | Handles data manipulation |
| **Pillow** | Processes images |
| **python-dotenv** | Manages environment variables |

---

## 10. Project Structure Explained

```
TruthOS/
│
├── app.py                    # MAIN FILE - The entry point
│                              # Contains the Streamlit interface
│                              # Handles user interactions
│                              # Displays results
│
├── backend.py                # THE BRAIN - All analysis logic
│                              # Contains all 8 AI agents
│                              # URL analysis functions
│                              # Content pattern detection
│                              # Trust score calculation
│                              # Report generation
│                              # Database operations
│
├── frontend.py               # THE FACE - UI components
│                              # Custom CSS styling
│                              # Visual elements (gauges, cards)
│                              # Dashboard components
│                              # Report display functions
│
├── gemini_evidence.py        # THE NORMALIZER - Data cleanup
│                              # Converts AI output to clean format
│                              # Ensures data consistency
│
├── verify_backend.py         # THE TESTER - Verification script
│                              # Tests backend functions
│                              # Validates scoring logic
│
├── requirements.txt          # THE SHOPPING LIST - Dependencies
│                              # Lists all libraries needed
│
├── .env                      # THE KEY - API credentials
│                              # Stores your Gemini API key
│
├── truthos.db                # THE MEMORY - SQLite database
│                              # Stores all analysis history
│
├── uploads/                  # THE FILING CABINET - Uploaded files
│                              # Stores images, PDFs, etc.
│
├── reports/                  # THE LIBRARY - Generated reports
│                              # Contains all saved reports
│                              # (JSON, Markdown, HTML, PDF)
│
├── history/                  # THE DIARY - Analysis history
│                              # JSON logs of all analyses
│
├── assets/                   # THE DECORATIONS - Static files
│                              # Images for the UI
│
├── tests/                    # THE QUALITY CHECK - Test files
│                              # Automated tests
│
├── __pycache__/              # THE CACHE - Python cache
│                              # Auto-generated, don't touch
│
└── README.md                 # THE MANUAL - Project documentation
```

---

## 11. How to Run TruthOS

### Prerequisites (What You Need)

1. **Python 3.13 or newer**
   - Download from: https://python.org
   - When installing, check "Add Python to PATH"

2. **Google Gemini API Key**
   - Go to: https://aistudio.google.com/apikey
   - Sign in with your Google account
   - Click "Create API Key"
   - Copy the key

### Installation Steps

**Step 1: Open Terminal/Command Prompt**
- Windows: Press Win+R, type "cmd", press Enter
- Mac: Press Cmd+Space, type "terminal", press Enter

**Step 2: Navigate to Project Folder**
```bash
cd C:\Users\nikit\Desktop\TRUTHOS_1\TruthOS
```

**Step 3: Install Required Libraries**
```bash
pip install -r requirements.txt
```

**Step 4: Configure API Key**
Create or edit the `.env` file:
```
GEMINI_API_KEY=paste_your_api_key_here
```

**Step 5: Run TruthOS**
```bash
streamlit run app.py
```

**Step 6: Open Browser**
TruthOS will automatically open at: http://localhost:8501

### Troubleshooting

| Problem | Solution |
|---------|----------|
| "Python not found" | Reinstall Python and check "Add to PATH" |
| "Module not found" | Run `pip install -r requirements.txt` |
| "API key invalid" | Check your `.env` file has the correct key |
| "Port already in use" | Close other Streamlit apps or use `streamlit run app.py --server.port 8502` |

---

## 12. Real-World Examples

### Example 1: Checking a News Article

**You submit:** A news article URL from a major news outlet

**TruthOS finds:**
- Domain: bbc.com (Trusted news source)
- HTTPS: Yes
- Professional writing
- Citations present
- No scam keywords
- Low bias

**Result:** Trust Score 92/100 - "Trustworthy"

---

### Example 2: Checking a Scam Website

**You submit:** A URL claiming "You won $1,000,000!"

**TruthOS finds:**
- Domain: random123.xyz (Unknown, suspicious TLD)
- HTTPS: No
- Scam keywords: "won", "claim now", "congratulations"
- Urgency tactics: "Act now!", "Limited time!"
- Emotional manipulation: "You won't believe!"
- No citations
- Poor grammar

**Result:** Trust Score 8/100 - "Likely Scam"

---

### Example 3: Checking a Health Claim

**You submit:** Text claiming "This fruit cures cancer!"

**TruthOS finds:**
- Category: Health claim
- No scientific citations
- No official sources
- Emotional language: "cures", "miracle"
- No methodology mentioned
- No peer-reviewed studies

**Result:** Trust Score 22/100 - "Likely Fraudulent"

**Recommendation:** Verify with WHO, CDC, or PubMed

---

### Example 4: Checking a Government Website

**You submit:** A URL ending in .gov

**TruthOS finds:**
- Domain: whitehouse.gov (Trusted government domain)
- HTTPS: Yes
- Valid SSL: Yes
- Official publisher
- Professional writing
- Proper citations

**Result:** Trust Score 95/100 - "Highly Trustworthy"

---

## 13. Frequently Asked Questions

### General Questions

**Q: Is TruthOS free?**
A: Yes! TruthOS is completely free and open source.

**Q: Do I need to be a programmer to use it?**
A: No! Just install it and use the web interface. No coding required.

**Q: How accurate is TruthOS?**
A: TruthOS combines AI analysis with a mathematical scoring system. It's very good at detecting common scam patterns and misinformation, but it's not perfect. Always use your own judgment too.

**Q: Can TruthOS check images?**
A: Yes! TruthOS can analyze images, screenshots, and even extract text from images using AI.

**Q: Does TruthOS store my data?**
A: TruthOS saves analysis reports locally on your computer. Nothing is sent to external servers except the content you choose to analyze (which goes to Google Gemini AI for analysis).

---

### Technical Questions

**Q: What is an API key?**
A: An API key is like a password that lets TruthOS talk to Google's AI. You need it for the AI analysis to work.

**Q: What happens if I don't have an API key?**
A: TruthOS will still work but with limited functionality. It can do local analysis (checking URLs, patterns, keywords) but cannot use the AI agents.

**Q: Can I run TruthOS without internet?**
A: Partially. The URL analysis and local pattern detection work offline. However, the AI agents require internet to communicate with Google Gemini.

**Q: How long does analysis take?**
A: Usually 30-60 seconds. The time depends on content length and internet speed.

**Q: Can I use TruthOS commercially?**
A: Yes! TruthOS is released under the MIT License, which allows commercial use.

---

## 14. Glossary

| Term | Simple Definition |
|------|-------------------|
| **AI (Artificial Intelligence)** | Computer programs that can think and learn like humans |
| **Agent** | A specialized AI program that does one specific task |
| **API Key** | A password that lets your program access a service (like Google AI) |
| **Backend** | The behind-the-scenes code that does the actual work |
| **BeautifulSoup** | A Python library for reading website HTML |
| **Clickbait** | Headlines designed to trick you into clicking |
| **Confidence** | How sure the system is about its assessment |
| **Content Pattern** | Repeated characteristics found in the text |
| **Dashboard** | A visual display of statistics and charts |
| **Database** | An organized collection of information |
| **Deepfake** | AI-generated fake images or videos |
| **Deterministic** | Something that always gives the same result (like math) |
| **Domain** | The main part of a website address (like google.com) |
| **Evidence** | Information that supports or contradicts a claim |
| **Fact-check** | The process of verifying if something is true |
| **Frontend** | The part of the program you see and interact with |
| **Gemini** | Google's AI model that powers TruthOS's analysis |
| **JSON** | A format for storing and sharing data |
| **Misinformation** | False information spread unintentionally |
| **Phishing** | Fake websites designed to steal your information |
| **Pipeline** | A series of steps that happen one after another |
| **Plotly** | A library for creating interactive charts |
| **PyPDF2** | A library for reading PDF files |
| **Repository** | A storage space for your project files |
| **Scam** | Fraudulent schemes designed to steal money or data |
| **Score** | A number representing trustworthiness (0-100) |
| **SQLite** | A simple database built into Python |
| **Streamlit** | A tool for creating web apps with Python |
| **Trust Score** | The main number (0-100) indicating how trustworthy content is |
| **Typosquatting** | Fake domains that look like real ones (like g00gle.com) |
| **URL** | A web address (like https://example.com) |
| **URL Shortener** | Services that make long URLs short (like bit.ly) |

---

## Summary

TruthOS is a powerful tool that uses **8 AI agents working together** to analyze digital content and tell you if it's trustworthy. It checks:

1. **Where it came from** (Is the source legitimate?)
2. **What it says** (Are the claims verifiable?)
3. **How it's written** (Is it professional or emotional?)
4. **What's missing** (Are there citations? Sources?)
5. **What's hidden** (Is there manipulation? Scam tactics?)

The result is a clear **Trust Score (0-100)** with detailed explanations and actionable recommendations.

**Remember:** TruthOS is a tool to help you make informed decisions. It's not a replacement for your own judgment. Always verify important information using trusted sources.

---

*Last Updated: July 2026*
*TruthOS v1.0 - Digital Trust Verification System*
