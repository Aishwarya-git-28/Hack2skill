cat > ~/README.md << 'READMEEOF'
# 🌾 JanSaarthi — जनसारथी

> **AI-Powered Welfare Guidance for Rural India**  
> Your voice, your language, your rights.

---

## 📌 What is JanSaarthi?

JanSaarthi is a live, AI-powered assistant that helps rural and semi-urban citizens of India understand and access government welfare schemes — in their own language, with simple step-by-step guidance.

Built for the 800M+ citizens who struggle with language barriers, low digital literacy, and dependency on middlemen to access benefits they are already entitled to.

---

## 🚀 Live Demo

**App URL:** `http://44.202.201.104:8501`

---

## ✨ Features

- 🌐 **6 Indian Languages** — Hindi, Telugu, Malayalam, Kannada, Tamil, English
- 🤖 **AI Guidance** — Powered by AWS Bedrock (Claude) with a grounded knowledge base
- 🎯 **Eligibility Checker** — Enter your profile, instantly know which schemes you qualify for
- 📋 **Step-by-Step Roadmaps** — Documents needed, offices to visit, timelines
- 🔊 **Audio Responses** — Every answer is read aloud using text-to-speech
- 📍 **Office Locator** — Find nearest agriculture office or CSC via Google Maps
- 📱 **Low-bandwidth optimized** — Works on basic smartphones and slow connections

---

## 🏛️ Schemes Covered

| Scheme | Benefit |
|--------|---------|
| PM Kisan Samman Nidhi | ₹6000/year for farmer families |
| PM Fasal Bima Yojana | Crop insurance against natural calamities |
| Kisan Credit Card | Low-interest credit at effective 4% |
| PM-KUSUM Solar Pump | Up to 90% subsidy on solar irrigation pumps |

---

## 🏗️ Architecture

\`\`\`
User (Browser)
     │
     ▼
Streamlit Frontend (EC2 - Ubuntu)
     │
     ▼
AWS Lambda (Python) ──► Amazon Bedrock (Claude LLM)
     │                        │
     │                   Knowledge Base
     │                 (Scheme documents)
     ▼
Response in user's language + Audio playback (gTTS)
\`\`\`

### AWS Services Used
- **Amazon Bedrock** — LLM for intelligent scheme guidance
- **AWS Lambda** — Serverless backend API
- **Amazon S3** — Document storage
- **AWS IAM** — Secure access management

### Roadmap (Next Phase)
- Amazon Transcribe — Voice input in Indian languages
- Amazon Kendra — RAG-based scheme retrieval
- Amazon Polly — High-quality neural TTS
- Amazon DynamoDB — User profiles and history
- Amazon Cognito — User authentication

---

## 📁 Project Structure

\`\`\`
jansaarthi/
├── jansaarthi.py          # Streamlit frontend
├── lambda_function.py     # AWS Lambda backend
├── pm-kisan-structured.docx  # Scheme knowledge base
├── requirements.txt       # Python dependencies
├── requirements_clean.md  # Requirements specification
├── design_clean.md        # System design document
└── README.md              # This file
\`\`\`

---

## ⚙️ Setup & Run Locally

### Prerequisites
- Python 3.9+
- AWS account with Bedrock access

### Install dependencies
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### Run the app
\`\`\`bash
streamlit run jansaarthi.py
\`\`\`

### Deploy Lambda
1. Go to AWS Lambda Console
2. Create new function (Python 3.11)
3. Paste contents of \`lambda_function.py\`
4. Set timeout to 30 seconds
5. Enable Function URL with CORS

---

## 📦 Requirements

\`\`\`
streamlit
requests
gtts
\`\`\`

---

## 🌍 Target Users

- Rural and semi-urban farmers
- Elderly citizens
- Low-literacy populations
- First-time digital service users
- Visually impaired users

---

## 💡 Problem We Solve

| Problem | JanSaarthi Solution |
|---------|-------------------|
| Language barriers | 6 Indian languages supported |
| Complex government portals | Simple conversational AI |
| No awareness of schemes | Eligibility matching |
| Dependency on middlemen | Direct, accurate guidance |
| Low digital literacy | Voice output, simple UI |

---

## 🏆 Hackathon Submission

- **Event:** AWS Hackathon 2025
- **Track:** Social Impact / Digital India
- **Team:** 4 members
- **Built with:** AWS Bedrock, Lambda, Streamlit, Python

---

## 📊 Impact Potential

- **800M+** rural citizens who can benefit
- **50+** government schemes to be covered
- **10+** Indian languages in roadmap
- **1M+** MAU target at scale

---

## 🤝 Team

Built with ❤️ for Bharat — making government welfare accessible to every citizen.

---

*🌾 JanSaarthi · Powered by AWS Bedrock · Built for Digital India*
READMEEOF
