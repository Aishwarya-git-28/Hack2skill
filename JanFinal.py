import streamlit as st
import requests
from gtts import gTTS
import tempfile

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────
API_URL = "https://s555wbjttviy3d75lhlievox5i0ulhrv.lambda-url.us-east-1.on.aws/"

st.set_page_config(
    page_title="JanSaarthi | जनसारथी",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# STYLING
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Tiro+Devanagari+Hindi&family=DM+Sans:wght@300;400;500;600;700&display=swap');

:root {
    --green-deep:   #0d3b1e;
    --green-mid:    #1a6b38;
    --green-bright: #2ecc71;
    --gold:         #f0a500;
    --cream:        #fdf8f0;
    --surface:      #ffffff;
    --text-primary: #0d1f10;
    --text-muted:   #5a7a62;
    --border:       #d4e8da;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--cream);
    color: var(--text-primary);
}

/* ── HERO BANNER ── */
.hero {
    background: linear-gradient(135deg, var(--green-deep) 0%, #155a2e 60%, #1a6b38 100%);
    border-radius: 24px;
    padding: 40px 48px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: "🌾";
    position: absolute;
    font-size: 180px;
    right: -20px;
    top: -30px;
    opacity: 0.07;
    pointer-events: none;
}
.hero-eyebrow {
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 8px;
}
.hero-title {
    font-family: 'Tiro Devanagari Hindi', serif;
    font-size: 52px;
    font-weight: 700;
    color: #ffffff !important;
    line-height: 1.1;
    margin: 0 0 8px 0;
}
.hero-sub {
    font-size: 18px;
    color: rgba(255,255,255,0.7);
    margin: 0 0 24px 0;
    font-weight: 300;
}
.hero-stats {
    display: flex;
    gap: 32px;
    flex-wrap: wrap;
}
.stat-item {
    text-align: left;
}
.stat-number {
    font-size: 26px;
    font-weight: 700;
    color: var(--gold);
    line-height: 1;
}
.stat-label {
    font-size: 12px;
    color: rgba(255,255,255,0.55);
    margin-top: 2px;
}

/* ── LANGUAGE PILLS ── */
.lang-row {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 28px;
}
.lang-pill {
    padding: 8px 20px;
    border-radius: 100px;
    border: 2px solid var(--border);
    background: white;
    color: var(--green-mid);
    font-size: 14px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s;
}
.lang-pill.active {
    background: var(--green-mid);
    border-color: var(--green-mid);
    color: white;
}

/* ── SECTION TITLE ── */
.section-title {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 16px;
}

/* ── SERVICE CARDS ── */
.scheme-card {
    background: white;
    border-radius: 20px;
    padding: 24px;
    border: 1.5px solid var(--border);
    height: 100%;
    transition: all 0.25s ease;
    position: relative;
    overflow: hidden;
}
.scheme-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0;
    width: 100%; height: 4px;
    background: linear-gradient(90deg, var(--green-bright), var(--gold));
    transform: scaleX(0);
    transform-origin: left;
    transition: transform 0.3s ease;
}
.scheme-card:hover::after { transform: scaleX(1); }
.scheme-card:hover { box-shadow: 0 8px 30px rgba(13,59,30,0.12); transform: translateY(-3px); }
.card-icon { font-size: 32px; margin-bottom: 12px; }
.card-title { font-size: 15px; font-weight: 600; color: var(--green-deep); margin-bottom: 4px; }
.card-desc { font-size: 13px; color: var(--text-muted); line-height: 1.5; }
.card-tag {
    display: inline-block;
    margin-top: 12px;
    padding: 3px 10px;
    background: #e8f5ee;
    color: var(--green-mid);
    border-radius: 100px;
    font-size: 11px;
    font-weight: 600;
}

/* ── CHAT ── */
.chat-container {
    background: white;
    border-radius: 20px;
    border: 1.5px solid var(--border);
    padding: 24px;
    margin-top: 8px;
}
.chat-hint {
    text-align: center;
    color: var(--text-muted);
    font-size: 14px;
    padding: 32px 0;
}
.chat-hint-icon { font-size: 40px; margin-bottom: 8px; }

/* ── OFFICE FINDER ── */
.office-box {
    background: white;
    border-radius: 20px;
    border: 1.5px solid var(--border);
    padding: 24px;
    margin-bottom: 24px;
}

/* ── STEPS (response rendering) ── */
.step-block {
    background: #f2fbf5;
    border-left: 4px solid var(--green-bright);
    border-radius: 0 12px 12px 0;
    padding: 12px 16px;
    margin: 8px 0;
    font-size: 14px;
}

/* ── STREAMLIT OVERRIDES ── */
div[data-testid="stChatMessage"] {
    background: #f7fdf9 !important;
    border-radius: 16px !important;
    border: 1px solid var(--border) !important;
    padding: 16px !important;
    margin-bottom: 12px !important;
}
div[data-testid="stChatMessage"][data-testid*="assistant"] {
    background: white !important;
}
.stChatInputContainer {
    border-radius: 16px !important;
}
div[data-testid="stButton"] button {
    border-radius: 10px !important;
    border: 1.5px solid var(--green-mid) !important;
    color: var(--green-mid) !important;
    background: white !important;
    font-weight: 500 !important;
    transition: all 0.2s !important;
}
div[data-testid="stButton"] button:hover {
    background: var(--green-mid) !important;
    color: white !important;
}
.stTextInput input {
    border-radius: 10px !important;
    border: 1.5px solid var(--border) !important;
}
.stTextInput input:focus {
    border-color: var(--green-mid) !important;
    box-shadow: 0 0 0 3px rgba(26,107,56,0.1) !important;
}
footer { visibility: hidden; }
#MainMenu { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state.lang = "en"
if "messages" not in st.session_state:
    st.session_state.messages = []

# ─────────────────────────────────────────────
# LANGUAGE CONFIG  (code → display name + full name for LLM)
# ─────────────────────────────────────────────
LANGUAGES = {
    "en": {"label": "English",   "full": "English",    "gtts": "en"},
    "hi": {"label": "हिन्दी",    "full": "Hindi",      "gtts": "hi"},
    "te": {"label": "తెలుగు",    "full": "Telugu",     "gtts": "te"},
    "ml": {"label": "മലയാളം",   "full": "Malayalam",  "gtts": "ml"},
    "kn": {"label": "ಕನ್ನಡ",    "full": "Kannada",    "gtts": "kn"},
    "ta": {"label": "தமிழ்",    "full": "Tamil",      "gtts": "ta"},
}

# ─────────────────────────────────────────────
# UI TEXT (all strings in all languages)
# ─────────────────────────────────────────────
UI = {
    "en": {
        "eyebrow": "GOVERNMENT WELFARE AI ASSISTANT",
        "title": "JanSaarthi",
        "subtitle": "Your voice, your language, your rights.",
        "stat1_n": "50+", "stat1_l": "Schemes Covered",
        "stat2_n": "6",   "stat2_l": "Languages",
        "stat3_n": "24/7","stat3_l": "Available",
        "lang_label": "Select Language",
        "schemes": "POPULAR SCHEMES",
        "cards": [
            {"icon": "🌾", "title": "PM Kisan Samman Nidhi", "desc": "₹6000/year income support for farmer families", "tag": "Agriculture"},
            {"icon": "🌧️", "title": "Pradhan Mantri Fasal Bima", "desc": "Crop insurance against natural calamities", "tag": "Insurance"},
            {"icon": "🏦", "title": "Kisan Credit Card", "desc": "Low-interest credit for farming needs", "tag": "Finance"},
            {"icon": "☀️", "title": "Solar Pump Subsidy", "desc": "Up to 90% subsidy on solar irrigation pumps", "tag": "Energy"},
        ],
        "learn": "Ask about this →",
        "office_title": "📍 Find Nearest Government Office",
        "office_ph": "Enter your district or city...",
        "office_btn": "Search",
        "office_maps": "Open in Google Maps",
        "chat_section": "ASK JANSAARTHI",
        "chat_hint": "Ask me anything about government schemes, eligibility, or documents.",
        "chat_ph": "Type your question or select a scheme above...",
        "thinking": "Consulting JanSaarthi AI...",
        "error": "⚠️ Could not connect. Please try again.",
        "sb_title": "🎯 Quick Eligibility Check",
        "sb_desc": "Fill your profile to find which schemes you qualify for.",
        "sb_age": "Your Age", "sb_land": "Do you own agricultural land?",
        "sb_land_y": "Yes", "sb_land_n": "No",
        "sb_tax": "Do you pay income tax?", "sb_tax_n": "No", "sb_tax_y": "Yes",
        "sb_govt": "Government job?", "sb_govt_n": "No", "sb_govt_d": "Yes (Group D/MTS)", "sb_govt_y": "Yes (Other)",
        "sb_pen": "Monthly pension above ₹10,000?", "sb_pen_n": "No", "sb_pen_y": "Yes",
        "sb_btn": "✅ Check My Eligibility", "sb_clear": "🗑️ Clear Conversation",
    },
    "hi": {
        "eyebrow": "सरकारी कल्याण AI सहायक",
        "title": "जनसारथी",
        "subtitle": "आपकी आवाज़, आपकी भाषा, आपके अधिकार।",
        "stat1_n": "50+", "stat1_l": "योजनाएँ",
        "stat2_n": "6",   "stat2_l": "भाषाएँ",
        "stat3_n": "24/7","stat3_l": "उपलब्ध",
        "lang_label": "भाषा चुनें",
        "schemes": "लोकप्रिय योजनाएँ",
        "cards": [
            {"icon": "🌾", "title": "पीएम किसान सम्मान निधि", "desc": "किसान परिवारों को ₹6000/वर्ष आय सहायता", "tag": "कृषि"},
            {"icon": "🌧️", "title": "प्रधानमंत्री फसल बीमा", "desc": "प्राकृतिक आपदाओं से फसल बीमा", "tag": "बीमा"},
            {"icon": "🏦", "title": "किसान क्रेडिट कार्ड", "desc": "खेती के लिए कम ब्याज पर ऋण", "tag": "वित्त"},
            {"icon": "☀️", "title": "सोलर पंप सब्सिडी", "desc": "सोलर सिंचाई पंप पर 90% तक सब्सिडी", "tag": "ऊर्जा"},
        ],
        "learn": "इसके बारे में पूछें →",
        "office_title": "📍 नज़दीकी सरकारी कार्यालय खोजें",
        "office_ph": "अपना जिला या शहर दर्ज करें...",
        "office_btn": "खोजें",
        "office_maps": "Google Maps में खोलें",
        "chat_section": "जनसारथी से पूछें",
        "chat_hint": "सरकारी योजनाओं, पात्रता या दस्तावेज़ों के बारे में कुछ भी पूछें।",
        "chat_ph": "अपना सवाल टाइप करें...",
        "thinking": "जनसारथी AI से पूछ रहे हैं...",
        "error": "⚠️ कनेक्शन विफल। कृपया पुनः प्रयास करें।",
        "sb_title": "🎯 पात्रता जांच", "sb_desc": "अपनी जानकारी भरें और जानें कि आप किन योजनाओं के लिए पात्र हैं।",
        "sb_age": "आपकी उम्र", "sb_land": "क्या आपके पास कृषि भूमि है?",
        "sb_land_y": "हाँ", "sb_land_n": "नहीं",
        "sb_tax": "क्या आप आयकर देते हैं?", "sb_tax_n": "नहीं", "sb_tax_y": "हाँ",
        "sb_govt": "सरकारी नौकरी?", "sb_govt_n": "नहीं", "sb_govt_d": "हाँ (ग्रुप D)", "sb_govt_y": "हाँ (अन्य)",
        "sb_pen": "मासिक पेंशन ₹10,000 से अधिक?", "sb_pen_n": "नहीं", "sb_pen_y": "हाँ",
        "sb_btn": "✅ पात्रता जांचें", "sb_clear": "🗑️ बातचीत साफ़ करें",
    },
    "te": {
        "eyebrow": "ప్రభుత్వ సంక్షేమ AI సహాయకుడు",
        "title": "జనసారథి",
        "subtitle": "మీ వాయిస్, మీ భాష, మీ హక్కులు.",
        "stat1_n": "50+", "stat1_l": "పథకాలు",
        "stat2_n": "6",   "stat2_l": "భాషలు",
        "stat3_n": "24/7","stat3_l": "అందుబాటులో",
        "lang_label": "భాష ఎంచుకోండి",
        "schemes": "ప్రముఖ పథకాలు",
        "cards": [
            {"icon": "🌾", "title": "పీఎం కిసాన్ సమ్మాన్ నిధి", "desc": "రైతు కుటుంబాలకు ₹6000/సంవత్సరం", "tag": "వ్యవసాయం"},
            {"icon": "🌧️", "title": "పంట బీమా పథకం", "desc": "ప్రకృతి విపత్తుల నుండి పంట రక్షణ", "tag": "బీమా"},
            {"icon": "🏦", "title": "కిసాన్ క్రెడిట్ కార్డ్", "desc": "వ్యవసాయ అవసరాలకు తక్కువ వడ్డీ రుణం", "tag": "ఆర్థికం"},
            {"icon": "☀️", "title": "సోలార్ పంప్ సబ్సిడీ", "desc": "సోలార్ పంపులపై 90% వరకు సబ్సిడీ", "tag": "శక్తి"},
        ],
        "learn": "దీని గురించి అడగండి →",
        "office_title": "📍 సమీప ప్రభుత్వ కార్యాలయం కనుగొనండి",
        "office_ph": "మీ జిల్లా లేదా నగరం నమోదు చేయండి...",
        "office_btn": "వెతకండి",
        "office_maps": "Google Maps లో తెరవండి",
        "chat_section": "జనసారథిని అడగండి",
        "chat_hint": "ప్రభుత్వ పథకాలు, అర్హత లేదా పత్రాల గురించి ఏదైనా అడగండి.",
        "chat_ph": "మీ ప్రశ్న టైప్ చేయండి...",
        "thinking": "జనసారథి AI సంప్రదిస్తోంది...",
        "error": "⚠️ కనెక్షన్ విఫలమైంది. మళ్ళీ ప్రయత్నించండి.",
        "sb_title": "🎯 అర్హత తనిఖీ", "sb_desc": "మీ వివరాలు నమోదు చేయండి, మీకు అర్హమైన పథకాలు తెలుసుకోండి.",
        "sb_age": "మీ వయసు", "sb_land": "మీకు వ్యవసాయ భూమి ఉందా?",
        "sb_land_y": "అవును", "sb_land_n": "లేదు",
        "sb_tax": "మీరు ఆదాయపు పన్ను చెల్లిస్తారా?", "sb_tax_n": "లేదు", "sb_tax_y": "అవును",
        "sb_govt": "ప్రభుత్వ ఉద్యోగమా?", "sb_govt_n": "లేదు", "sb_govt_d": "అవును (గ్రూప్ D)", "sb_govt_y": "అవును (ఇతర)",
        "sb_pen": "నెలసరి పెన్షన్ ₹10,000 కంటే ఎక్కువా?", "sb_pen_n": "లేదు", "sb_pen_y": "అవును",
        "sb_btn": "✅ అర్హత తనిఖీ చేయండి", "sb_clear": "🗑️ సంభాషణ తొలగించు",
    },
    "ml": {
        "eyebrow": "സർക്കാർ ക്ഷേമ AI അസിസ്റ്റന്റ്",
        "title": "ജനസാരഥി",
        "subtitle": "നിങ്ങളുടെ ശബ്ദം, നിങ്ങളുടെ ഭാഷ, നിങ്ങളുടെ അവകാശങ്ങൾ.",
        "stat1_n": "50+", "stat1_l": "പദ്ധതികൾ",
        "stat2_n": "6",   "stat2_l": "ഭാഷകൾ",
        "stat3_n": "24/7","stat3_l": "ലഭ്യം",
        "lang_label": "ഭാഷ തിരഞ്ഞെടുക്കുക",
        "schemes": "പ്രമുഖ പദ്ധതികൾ",
        "cards": [
            {"icon": "🌾", "title": "പിഎം കിസാൻ സമ്മാൻ നിധി", "desc": "കർഷക കുടുംബങ്ങൾക്ക് ₹6000/വർഷം", "tag": "കൃഷി"},
            {"icon": "🌧️", "title": "വിള ഇൻഷുറൻസ് പദ്ധതി", "desc": "പ്രകൃതി ദുരന്തങ്ങളിൽ നിന്ന് വിള സംരക്ഷണം", "tag": "ഇൻഷുറൻസ്"},
            {"icon": "🏦", "title": "കിസാൻ ക്രെഡിറ്റ് കാർഡ്", "desc": "കൃഷി ആവശ്യങ്ങൾക്ക് കുറഞ്ഞ പലിശ വായ്പ", "tag": "ധനകാര്യം"},
            {"icon": "☀️", "title": "സോളാർ പമ്പ് സബ്‌സിഡി", "desc": "സോളാർ പമ്പുകളിൽ 90% വരെ സബ്‌സിഡി", "tag": "ഊർജ്ജം"},
        ],
        "learn": "ഇതിനെ കുറിച്ച് ചോദിക്കുക →",
        "office_title": "📍 അടുത്തുള്ള സർക്കാർ ഓഫീസ് കണ്ടെത്തുക",
        "office_ph": "നിങ്ങളുടെ ജില്ല അല്ലെങ്കിൽ നഗരം നൽകുക...",
        "office_btn": "തിരയുക",
        "office_maps": "Google Maps-ൽ തുറക്കുക",
        "chat_section": "ജനസാരഥിയോട് ചോദിക്കുക",
        "chat_hint": "സർക്കാർ പദ്ധതികൾ, യോഗ്യത, രേഖകൾ എന്നിവ കുറിച്ച് ചോദിക്കൂ.",
        "chat_ph": "നിങ്ങളുടെ ചോദ്യം ടൈപ്പ് ചെയ്യുക...",
        "thinking": "ജനസാരഥി AI ആലോചിക്കുന്നു...",
        "error": "⚠️ കണക്ഷൻ പരാജയപ്പെട്ടു. വീണ്ടും ശ്രമിക്കൂ.",
        "sb_title": "🎯 യോഗ്യത പരിശോധന", "sb_desc": "നിങ്ങളുടെ വിവരങ്ങൾ നൽകൂ, ഏതൊക്കെ പദ്ധതികൾ ലഭിക്കുമെന്ന് അറിയൂ.",
        "sb_age": "നിങ്ങളുടെ പ്രായം", "sb_land": "കൃഷി ഭൂമി ഉണ്ടോ?",
        "sb_land_y": "ഉണ്ട്", "sb_land_n": "ഇല്ല",
        "sb_tax": "ആദായ നികുതി അടയ്ക്കുന്നുണ്ടോ?", "sb_tax_n": "ഇല്ല", "sb_tax_y": "ഉണ്ട്",
        "sb_govt": "സർക്കാർ ജോലിയുണ്ടോ?", "sb_govt_n": "ഇല്ല", "sb_govt_d": "ഉണ്ട് (ഗ്രൂപ്പ് D)", "sb_govt_y": "ഉണ്ട് (മറ്റുള്ളവ)",
        "sb_pen": "മാസ പെൻഷൻ ₹10,000-ൽ കൂടുതലോ?", "sb_pen_n": "ഇല്ല", "sb_pen_y": "ഉണ്ട്",
        "sb_btn": "✅ യോഗ്യത പരിശോധിക്കൂ", "sb_clear": "🗑️ സംഭാഷണം മായ്ക്കൂ",
    },
    "kn": {
        "eyebrow": "ಸರ್ಕಾರಿ ಕಲ್ಯಾಣ AI ಸಹಾಯಕ",
        "title": "ಜನಸಾರಥಿ",
        "subtitle": "ನಿಮ್ಮ ಧ್ವನಿ, ನಿಮ್ಮ ಭಾಷೆ, ನಿಮ್ಮ ಹಕ್ಕುಗಳು.",
        "stat1_n": "50+", "stat1_l": "ಯೋಜನೆಗಳು",
        "stat2_n": "6",   "stat2_l": "ಭಾಷೆಗಳು",
        "stat3_n": "24/7","stat3_l": "ಲಭ್ಯ",
        "lang_label": "ಭಾಷೆ ಆಯ್ಕೆ ಮಾಡಿ",
        "schemes": "ಜನಪ್ರಿಯ ಯೋಜನೆಗಳು",
        "cards": [
            {"icon": "🌾", "title": "ಪಿಎಂ ಕಿಸಾನ್ ಸಮ್ಮಾನ್ ನಿಧಿ", "desc": "ರೈತ ಕುಟುಂಬಗಳಿಗೆ ₹6000/ವರ್ಷ", "tag": "ಕೃಷಿ"},
            {"icon": "🌧️", "title": "ಬೆಳೆ ವಿಮಾ ಯೋಜನೆ", "desc": "ನೈಸರ್ಗಿಕ ವಿಕೋಪಗಳಿಂದ ಬೆಳೆ ರಕ್ಷಣೆ", "tag": "ವಿಮೆ"},
            {"icon": "🏦", "title": "ಕಿಸಾನ್ ಕ್ರೆಡಿಟ್ ಕಾರ್ಡ್", "desc": "ಕೃಷಿ ಅಗತ್ಯಗಳಿಗೆ ಕಡಿಮೆ ಬಡ್ಡಿ ಸಾಲ", "tag": "ಹಣಕಾಸು"},
            {"icon": "☀️", "title": "ಸೋಲಾರ್ ಪಂಪ್ ಸಬ್ಸಿಡಿ", "desc": "ಸೋಲಾರ್ ಪಂಪ್‌ಗಳಿಗೆ 90% ವರೆಗೆ ಸಬ್ಸಿಡಿ", "tag": "ಶಕ್ತಿ"},
        ],
        "learn": "ಇದರ ಬಗ್ಗೆ ಕೇಳಿ →",
        "office_title": "📍 ಹತ್ತಿರದ ಸರ್ಕಾರಿ ಕಚೇರಿ ಹುಡುಕಿ",
        "office_ph": "ನಿಮ್ಮ ಜಿಲ್ಲೆ ಅಥವಾ ನಗರ ನಮೂದಿಸಿ...",
        "office_btn": "ಹುಡುಕಿ",
        "office_maps": "Google Maps ನಲ್ಲಿ ತೆರೆಯಿರಿ",
        "chat_section": "ಜನಸಾರಥಿಯನ್ನು ಕೇಳಿ",
        "chat_hint": "ಸರ್ಕಾರಿ ಯೋಜನೆಗಳು, ಅರ್ಹತೆ ಅಥವಾ ದಾಖಲೆಗಳ ಬಗ್ಗೆ ಕೇಳಿ.",
        "chat_ph": "ನಿಮ್ಮ ಪ್ರಶ್ನೆ ಟೈಪ್ ಮಾಡಿ...",
        "thinking": "ಜನಸಾರಥಿ AI ಸಮಾಲೋಚಿಸುತ್ತಿದೆ...",
        "error": "⚠️ ಸಂಪರ್ಕ ವಿಫಲವಾಯಿತು. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.",
        "sb_title": "🎯 ಅರ್ಹತೆ ಪರಿಶೀಲನೆ", "sb_desc": "ನಿಮ್ಮ ಮಾಹಿತಿ ತುಂಬಿ, ನೀವು ಯಾವ ಯೋಜನೆಗಳಿಗೆ ಅರ್ಹರೆಂದು ತಿಳಿಯಿರಿ.",
        "sb_age": "ನಿಮ್ಮ ವಯಸ್ಸು", "sb_land": "ನಿಮಗೆ ಕೃಷಿ ಭೂಮಿ ಇದೆಯೇ?",
        "sb_land_y": "ಹೌದು", "sb_land_n": "ಇಲ್ಲ",
        "sb_tax": "ಆದಾಯ ತೆರಿಗೆ ಕಟ್ಟುತ್ತೀರಾ?", "sb_tax_n": "ಇಲ್ಲ", "sb_tax_y": "ಹೌದು",
        "sb_govt": "ಸರ್ಕಾರಿ ಉದ್ಯೋಗವೇ?", "sb_govt_n": "ಇಲ್ಲ", "sb_govt_d": "ಹೌದು (ಗ್ರೂಪ್ D)", "sb_govt_y": "ಹೌದು (ಇತರ)",
        "sb_pen": "ಮಾಸಿಕ ಪಿಂಚಣಿ ₹10,000 ಮೀರಿದೆಯೇ?", "sb_pen_n": "ಇಲ್ಲ", "sb_pen_y": "ಹೌದು",
        "sb_btn": "✅ ಅರ್ಹತೆ ಪರಿಶೀಲಿಸಿ", "sb_clear": "🗑️ ಸಂಭಾಷಣೆ ತೆರವುಗೊಳಿಸಿ",
    },
    "ta": {
        "eyebrow": "அரசு நலன் AI உதவியாளர்",
        "title": "ஜன்சாரதி",
        "subtitle": "உங்கள் குரல், உங்கள் மொழி, உங்கள் உரிமைகள்.",
        "stat1_n": "50+", "stat1_l": "திட்டங்கள்",
        "stat2_n": "6",   "stat2_l": "மொழிகள்",
        "stat3_n": "24/7","stat3_l": "கிடைக்கும்",
        "lang_label": "மொழி தேர்வு செய்யவும்",
        "schemes": "பிரபல திட்டங்கள்",
        "cards": [
            {"icon": "🌾", "title": "பிஎம் கிசான் சம்மான் நிதி", "desc": "விவசாய குடும்பங்களுக்கு ₹6000/ஆண்டு", "tag": "விவசாயம்"},
            {"icon": "🌧️", "title": "பயிர் காப்பீட்டு திட்டம்", "desc": "இயற்கை சேதங்களிலிருந்து பயிர் பாதுகாப்பு", "tag": "காப்பீடு"},
            {"icon": "🏦", "title": "கிசான் கிரெடிட் கார்டு", "desc": "விவசாய தேவைகளுக்கு குறைந்த வட்டி கடன்", "tag": "நிதி"},
            {"icon": "☀️", "title": "சோலார் பம்ப் மானியம்", "desc": "சோலார் பம்புகளில் 90% வரை மானியம்", "tag": "ஆற்றல்"},
        ],
        "learn": "இதை பற்றி கேளுங்கள் →",
        "office_title": "📍 அருகிலுள்ள அரசு அலுவலகத்தை கண்டுபிடியுங்கள்",
        "office_ph": "உங்கள் மாவட்டம் அல்லது நகரம் உள்ளிடவும்...",
        "office_btn": "தேடு",
        "office_maps": "Google Maps ல் திற",
        "chat_section": "ஜன்சாரதியிடம் கேளுங்கள்",
        "chat_hint": "அரசு திட்டங்கள், தகுதி அல்லது ஆவணங்கள் பற்றி கேளுங்கள்.",
        "chat_ph": "உங்கள் கேள்வியை தட்டச்சு செய்யுங்கள்...",
        "thinking": "ஜன்சாரதி AI யோசிக்கிறது...",
        "error": "⚠️ இணைப்பு தோல்வியடைந்தது. மீண்டும் முயலவும்.",
        "sb_title": "🎯 தகுதி சரிபார்ப்பு", "sb_desc": "உங்கள் விவரங்களை பூர்த்தி செய்யுங்கள், எந்த திட்டங்களுக்கு தகுதியுடையீர்கள் என்று அறியுங்கள்.",
        "sb_age": "உங்கள் வயது", "sb_land": "உங்களிடம் விவசாய நிலம் உள்ளதா?",
        "sb_land_y": "ஆம்", "sb_land_n": "இல்லை",
        "sb_tax": "வருமான வரி செலுத்துகிறீர்களா?", "sb_tax_n": "இல்லை", "sb_tax_y": "ஆம்",
        "sb_govt": "அரசு வேலை உள்ளதா?", "sb_govt_n": "இல்லை", "sb_govt_d": "ஆம் (குரூப் D)", "sb_govt_y": "ஆம் (மற்றவை)",
        "sb_pen": "மாத ஓய்வூதியம் ₹10,000-க்கு மேலா?", "sb_pen_n": "இல்லை", "sb_pen_y": "ஆம்",
        "sb_btn": "✅ தகுதி சரிபார்க்கவும்", "sb_clear": "🗑️ உரையாடலை அழிக்கவும்",
    },
}

# ─────────────────────────────────────────────
# CURRENT LANGUAGE
# ─────────────────────────────────────────────
lang = st.session_state.lang
t = UI[lang]
lang_cfg = LANGUAGES[lang]

# ─────────────────────────────────────────────
# SIDEBAR — Eligibility Checker + Clear Chat (multilingual)
# ─────────────────────────────────────────────

# Sidebar translations
SIDEBAR = {
    "en": {
        "title":   "🎯 Quick Eligibility Check",
        "desc":    "Fill your profile to find which schemes you qualify for.",
        "age":     "Your Age",
        "land":    "Do you own agricultural land?",
        "land_y":  "Yes", "land_n": "No",
        "tax":     "Do you pay income tax?",
        "tax_n":   "No",  "tax_y":  "Yes",
        "govt":    "Government job?",
        "govt_n":  "No",  "govt_d": "Yes (Group D / MTS)", "govt_y": "Yes (Other)",
        "pension": "Monthly pension above ₹10,000?",
        "pen_n":   "No",  "pen_y":  "Yes",
        "btn":     "✅ Check My Eligibility",
        "clear":   "🗑️ Clear Conversation",
    },
    "hi": {
        "title":   "🎯 पात्रता जांच",
        "desc":    "अपनी जानकारी भरें और जानें कि आप किन योजनाओं के लिए पात्र हैं।",
        "age":     "आपकी उम्र",
        "land":    "क्या आपके पास कृषि भूमि है?",
        "land_y":  "हाँ", "land_n": "नहीं",
        "tax":     "क्या आप आयकर देते हैं?",
        "tax_n":   "नहीं", "tax_y": "हाँ",
        "govt":    "सरकारी नौकरी?",
        "govt_n":  "नहीं", "govt_d": "हाँ (ग्रुप D / MTS)", "govt_y": "हाँ (अन्य)",
        "pension": "मासिक पेंशन ₹10,000 से अधिक?",
        "pen_n":   "नहीं", "pen_y": "हाँ",
        "btn":     "✅ पात्रता जांचें",
        "clear":   "🗑️ बातचीत साफ़ करें",
    },
    "te": {
        "title":   "🎯 అర్హత తనిఖీ",
        "desc":    "మీ వివరాలు నమోదు చేయండి, మీకు అర్హమైన పథకాలు తెలుసుకోండి.",
        "age":     "మీ వయసు",
        "land":    "మీకు వ్యవసాయ భూమి ఉందా?",
        "land_y":  "అవును", "land_n": "లేదు",
        "tax":     "మీరు ఆదాయపు పన్ను చెల్లిస్తారా?",
        "tax_n":   "లేదు", "tax_y": "అవును",
        "govt":    "ప్రభుత్వ ఉద్యోగమా?",
        "govt_n":  "లేదు", "govt_d": "అవును (గ్రూప్ D)", "govt_y": "అవును (ఇతర)",
        "pension": "నెలసరి పెన్షన్ ₹10,000 కంటే ఎక్కువా?",
        "pen_n":   "లేదు", "pen_y": "అవును",
        "btn":     "✅ అర్హత తనిఖీ చేయండి",
        "clear":   "🗑️ సంభాషణ తొలగించు",
    },
    "ml": {
        "title":   "🎯 യോഗ്യത പരിശോധന",
        "desc":    "നിങ്ങളുടെ വിവരങ്ങൾ നൽകൂ, ഏതൊക്കെ പദ്ധതികൾ ലഭിക്കുമെന്ന് അറിയൂ.",
        "age":     "നിങ്ങളുടെ പ്രായം",
        "land":    "കൃഷി ഭൂമി ഉണ്ടോ?",
        "land_y":  "ഉണ്ട്", "land_n": "ഇല്ല",
        "tax":     "ആദായ നികുതി അടയ്ക്കുന്നുണ്ടോ?",
        "tax_n":   "ഇല്ല", "tax_y": "ഉണ്ട്",
        "govt":    "സർക്കാർ ജോലിയുണ്ടോ?",
        "govt_n":  "ഇല്ല", "govt_d": "ഉണ്ട് (ഗ്രൂപ്പ് D)", "govt_y": "ഉണ്ട് (മറ്റുള്ളവ)",
        "pension": "മാസ പെൻഷൻ ₹10,000-ൽ കൂടുതലോ?",
        "pen_n":   "ഇല്ല", "pen_y": "ഉണ്ട്",
        "btn":     "✅ യോഗ്യത പരിശോധിക്കൂ",
        "clear":   "🗑️ സംഭാഷണം മായ്ക്കൂ",
    },
    "kn": {
        "title":   "🎯 ಅರ್ಹತೆ ಪರಿಶೀಲನೆ",
        "desc":    "ನಿಮ್ಮ ಮಾಹಿತಿ ತುಂಬಿ, ನೀವು ಯಾವ ಯೋಜನೆಗಳಿಗೆ ಅರ್ಹರೆಂದು ತಿಳಿಯಿರಿ.",
        "age":     "ನಿಮ್ಮ ವಯಸ್ಸು",
        "land":    "ನಿಮಗೆ ಕೃಷಿ ಭೂಮಿ ಇದೆಯೇ?",
        "land_y":  "ಹೌದು", "land_n": "ಇಲ್ಲ",
        "tax":     "ಆದಾಯ ತೆರಿಗೆ ಕಟ್ಟುತ್ತೀರಾ?",
        "tax_n":   "ಇಲ್ಲ", "tax_y": "ಹೌದು",
        "govt":    "ಸರ್ಕಾರಿ ಉದ್ಯೋಗವೇ?",
        "govt_n":  "ಇಲ್ಲ", "govt_d": "ಹೌದು (ಗ್ರೂಪ್ D)", "govt_y": "ಹೌದು (ಇತರ)",
        "pension": "ಮಾಸಿಕ ಪಿಂಚಣಿ ₹10,000 ಮೀರಿದೆಯೇ?",
        "pen_n":   "ಇಲ್ಲ", "pen_y": "ಹೌದು",
        "btn":     "✅ ಅರ್ಹತೆ ಪರಿಶೀಲಿಸಿ",
        "clear":   "🗑️ ಸಂಭಾಷಣೆ ತೆರವುಗೊಳಿಸಿ",
    },
    "ta": {
        "title":   "🎯 தகுதி சரிபார்ப்பு",
        "desc":    "உங்கள் விவரங்களை பூர்த்தி செய்யுங்கள், எந்த திட்டங்களுக்கு தகுதியுடையீர்கள் என்று அறியுங்கள்.",
        "age":     "உங்கள் வயது",
        "land":    "உங்களிடம் விவசாய நிலம் உள்ளதா?",
        "land_y":  "ஆம்", "land_n": "இல்லை",
        "tax":     "வருமான வரி செலுத்துகிறீர்களா?",
        "tax_n":   "இல்லை", "tax_y": "ஆம்",
        "govt":    "அரசு வேலை உள்ளதா?",
        "govt_n":  "இல்லை", "govt_d": "ஆம் (குரூப் D)", "govt_y": "ஆம் (மற்றவை)",
        "pension": "மாத ஓய்வூதியம் ₹10,000-க்கு மேலா?",
        "pen_n":   "இல்லை", "pen_y": "ஆம்",
        "btn":     "✅ தகுதி சரிபார்க்கவும்",
        "clear":   "🗑️ உரையாடலை அழிக்கவும்",
    },
}

sb = SIDEBAR.get(lang, SIDEBAR["en"])

eligibility_prompt = None
with st.sidebar:
    st.markdown(f"## {t['sb_title']}")
    st.markdown(t["sb_desc"])
    st.markdown("---")
    age        = st.number_input(t["sb_age"], min_value=18, max_value=100, value=35)
    land       = st.selectbox(t["sb_land"],    [t["sb_land_y"], t["sb_land_n"]])
    income_tax = st.selectbox(t["sb_tax"],     [t["sb_tax_n"],  t["sb_tax_y"]])
    govt_job   = st.selectbox(t["sb_govt"],    [t["sb_govt_n"], t["sb_govt_d"], t["sb_govt_y"]])
    pension    = st.selectbox(t["sb_pen"],     [t["sb_pen_n"],  t["sb_pen_y"]])

    if st.button(t["sb_btn"], use_container_width=True):
        profile = (
            f"Age: {age}, Owns agricultural land: {land}, "
            f"Income tax payer: {income_tax}, Government employee: {govt_job}, "
            f"Pension above Rs.10000/month: {pension}."
        )
        eligibility_prompt = (
            f"Based on this profile — {profile} — "
            f"tell me clearly which of these schemes I am eligible or NOT eligible for: "
            f"PM Kisan, Kisan Credit Card (KCC), PM Fasal Bima Yojana (crop insurance), "
            f"and Solar Pump Subsidy. Give a YES or NO for each with a short reason. "
            f"Respond in {lang_cfg['full']}."
        )

    st.markdown("---")
    if st.button(t["sb_clear"], use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ─────────────────────────────────────────────
# HERO BANNER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="hero">
  <div class="hero-eyebrow">{t['eyebrow']}</div>
  <h1 class="hero-title" style="color:#ffffff !important;">{t['title']}</h1>
  <p class="hero-sub">{t['subtitle']}</p>
  <div class="hero-stats">
    <div class="stat-item"><div class="stat-number">{t['stat1_n']}</div><div class="stat-label">{t['stat1_l']}</div></div>
    <div class="stat-item"><div class="stat-number">{t['stat2_n']}</div><div class="stat-label">{t['stat2_l']}</div></div>
    <div class="stat-item"><div class="stat-number">{t['stat3_n']}</div><div class="stat-label">{t['stat3_l']}</div></div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# LANGUAGE SELECTOR  ← BUG FIX IS HERE
# Each button sets lang in session_state and reruns.
# We read st.session_state.lang at the TOP so next run
# everything (including t = UI[lang]) uses the new lang.
# ─────────────────────────────────────────────
st.markdown(f"<div class='section-title'>{t['lang_label']}</div>", unsafe_allow_html=True)

lang_cols = st.columns(len(LANGUAGES))
for i, (code, cfg) in enumerate(LANGUAGES.items()):
    with lang_cols[i]:
        active = "🟢 " if code == lang else ""
        if st.button(f"{active}{cfg['label']}", key=f"lang_{code}"):
            st.session_state.lang = code
            st.session_state.messages = []   # clear chat so context is fresh
            st.rerun()

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SCHEME CARDS
# ─────────────────────────────────────────────
st.markdown(f"<div class='section-title'>{t['schemes']}</div>", unsafe_allow_html=True)

auto_prompt = None
card_cols = st.columns(4)

SCHEME_PROMPTS = {
    "en": ["Tell me about PM Kisan Samman Nidhi scheme – eligibility, documents, and steps to apply",
           "Tell me about Pradhan Mantri Fasal Bima Yojana – eligibility and how to claim",
           "Tell me about Kisan Credit Card – how to apply and what documents are needed",
           "Tell me about Solar Pump Subsidy scheme – eligibility and application process"],
    "hi": ["पीएम किसान सम्मान निधि योजना के बारे में बताएं – पात्रता, दस्तावेज़ और आवेदन प्रक्रिया",
           "प्रधानमंत्री फसल बीमा योजना के बारे में बताएं – पात्रता और दावा कैसे करें",
           "किसान क्रेडिट कार्ड के बारे में बताएं – आवेदन और दस्तावेज़",
           "सोलर पंप सब्सिडी योजना के बारे में बताएं"],
    "te": ["పీఎం కిసాన్ పథకం గురించి చెప్పండి", "పంట బీమా పథకం గురించి చెప్పండి",
           "కిసాన్ క్రెడిట్ కార్డ్ గురించి చెప్పండి", "సోలార్ పంప్ సబ్సిడీ గురించి చెప్పండి"],
    "ml": ["പിഎം കിസാൻ പദ്ധതിയെ കുറിച്ച് പറയൂ", "വിള ഇൻഷുറൻസ് പദ്ധതിയെ കുറിച്ച് പറയൂ",
           "കിസാൻ ക്രെഡിറ്റ് കാർഡിനെ കുറിച്ച് പറയൂ", "സോളാർ പമ്പ് സബ്‌സിഡിയെ കുറിച്ച് പറയൂ"],
    "kn": ["ಪಿಎಂ ಕಿಸಾನ್ ಯೋಜನೆ ಬಗ್ಗೆ ತಿಳಿಸಿ", "ಬೆಳೆ ವಿಮಾ ಯೋಜನೆ ಬಗ್ಗೆ ತಿಳಿಸಿ",
           "ಕಿಸಾನ್ ಕ್ರೆಡಿಟ್ ಕಾರ್ಡ್ ಬಗ್ಗೆ ತಿಳಿಸಿ", "ಸೋಲಾರ್ ಪಂಪ್ ಸಬ್ಸಿಡಿ ಬಗ್ಗೆ ತಿಳಿಸಿ"],
    "ta": ["பிஎம் கிசான் திட்டம் பற்றி சொல்லுங்கள்", "பயிர் காப்பீட்டு திட்டம் பற்றி சொல்லுங்கள்",
           "கிசான் கிரெடிட் கார்டு பற்றி சொல்லுங்கள்", "சோலார் பம்ப் மானியம் பற்றி சொல்லுங்கள்"],
}
prompts = SCHEME_PROMPTS.get(lang, SCHEME_PROMPTS["en"])

for i, col in enumerate(card_cols):
    card = t["cards"][i]
    with col:
        st.markdown(f"""
        <div class="scheme-card">
          <div class="card-icon">{card['icon']}</div>
          <div class="card-title">{card['title']}</div>
          <div class="card-desc">{card['desc']}</div>
          <div class="card-tag">{card['tag']}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(t["learn"], key=f"scheme_{i}"):
            auto_prompt = prompts[i]

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# OFFICE FINDER
# ─────────────────────────────────────────────
st.markdown(f"""<div class="office-box">
<div class="section-title">{t['office_title']}</div>
</div>""", unsafe_allow_html=True)

with st.container():
    oa, ob = st.columns([4, 1])
    city_input = oa.text_input("city", label_visibility="collapsed", placeholder=t["office_ph"])
    if ob.button(t["office_btn"]):
        if city_input.strip():
            maps_url = f"https://www.google.com/maps/search/agriculture+government+office+{city_input.replace(' ', '+')}"
            st.success(f"Searching offices near **{city_input}**...")
            st.markdown(f"👉 [{t['office_maps']}]({maps_url})")
        else:
            st.warning("Please enter a city or district name.")

st.divider()

# ─────────────────────────────────────────────
# CHAT INTERFACE
# ─────────────────────────────────────────────
st.markdown(f"<div class='section-title'>{t['chat_section']}</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# CHAT HISTORY + TEXT INPUT
# ─────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown(f"""
    <div class="chat-hint">
      <div class="chat-hint-icon">💬</div>
      {t['chat_hint']}
    </div>
    """, unsafe_allow_html=True)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

chat_input  = st.chat_input(t["chat_ph"])
final_input = chat_input or auto_prompt or eligibility_prompt

if final_input:
    st.session_state.messages.append({"role": "user", "content": final_input})
    with st.chat_message("user"):
        st.markdown(final_input)

    with st.chat_message("assistant"):
        with st.spinner(t["thinking"]):
            try:
                res = requests.post(
                    API_URL,
                    json={"prompt": final_input, "language": lang_cfg["full"]},
                    timeout=30
                )
                ans = res.text
            except Exception:
                ans = t["error"]

        st.markdown(ans)

        try:
            clean = ans.replace("*","").replace("#","").replace("|","")
            tts   = gTTS(clean[:2000], lang=lang_cfg["gtts"])
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                tts.save(fp.name)
                st.audio(fp.name, format="audio/mp3")
        except Exception:
            pass

    st.session_state.messages.append({"role": "assistant", "content": ans})

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding:40px 0 20px; color:#5a7a62; font-size:13px;">
  🌾 JanSaarthi · Powered by AWS Bedrock · Built for Bharat
</div>
""", unsafe_allow_html=True)
