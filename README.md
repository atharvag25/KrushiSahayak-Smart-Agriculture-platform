# 🌾 KrushiSahayak (कृषी सहायक) — Smart Agriculture Platform

An intelligent, full-stack farming assistant built for Indian farmers. It combines Machine Learning, Generative AI, real-time weather monitoring, multilingual support, voice assistant, and SMS alerts to help farmers make data-driven decisions.

---

## 🚀 Features

### 🤖 AI-Powered Crop Recommendation
- Trained **Random Forest** model predicts the top 3 best crops based on soil parameters (N, P, K, pH) and real-time weather
- Confidence scores (Match Score %) shown for each recommendation
- Farmer can **select any of the 3 crops** to generate a farming plan — not just the top result

### 📅 Crop-Specific AI Farming Plan
- Generates a **detailed day-by-day farming itinerary** from Day 1 to harvest
- Plans are **unique per crop** — Wheat gets 120 days, Rice gets 150 days, Maize gets 90 days, Sugarcane gets 365 days, etc.
- Each crop has its own phase names, sowing method, seed rate, irrigation schedule, fertilizer doses, and pest alerts
- Powered by **Groq LLaMA 3.3-70B** with a built-in **crop knowledge base of 22 crops**
- Maharashtra-aware: includes local variety names, GI tag info, and best seasons

### 🌾 Maharashtra Regional Crop Intelligence
- Built-in knowledge base covering **22 Maharashtra districts**
- Surfaces GI-tagged crops (Alphonso Mango, Nagpuri Orange, Jalgaon Banana, Sangli Turmeric, Poona Fig, Palghar Chikoo)
- Region-specific crop badges shown alongside ML recommendations

### 🌦️ Real-Time Weather Monitoring
- Live geocoding via **Open-Meteo API** — fetches actual weather for any city
- Monitors: temperature, rainfall, humidity, wind speed, WMO weather condition
- Detects severe events: thunderstorms, heavy rainfall, extreme heat, strong winds, high humidity

### 📱 SMS Weather Alerts (Twilio)
- Automatic SMS alerts sent when severe weather is detected in a farmer's location
- Hourly background scheduler checks all registered locations
- Farmers can register their phone number directly from the Alerts page

### 🔬 Crop Disease Detection
- **CNN model** trained on PlantVillage dataset — 38 disease classes
- Upload a leaf image → get disease name, confidence score, and treatment recommendation
- Covers Apple, Corn, Grape, Tomato, Potato, Strawberry, and more

### 🧪 Fertilizer Recommendation
- **ANN model** trained on fertilizer dataset
- Recommends optimal fertilizer based on soil NPK, moisture, soil type, and crop type

### 🗣️ Multilingual Voice Assistant
- Supports **English, Hindi (हिंदी), and Marathi (मराठी)**
- Browser-based Web Speech API for voice input
- Full UI translation across all pages

### 💬 AI Farming Chatbot
- Multilingual chatbot powered by **Groq LLaMA**
- Answers farming queries in the farmer's preferred language
- Detects language automatically

---

## 🏗️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18 + Vite, Lucide Icons |
| Backend | FastAPI (Python) |
| Database | SQLite via SQLAlchemy |
| ML Models | Scikit-learn (Random Forest), TensorFlow/Keras (CNN, ANN) |
| AI Plan & Chat | Groq API — LLaMA 3.3-70B |
| Crop Knowledge | Custom 22-crop agronomic profile database |
| Weather | Open-Meteo API (free, no key needed) |
| SMS | Twilio SMS API |
| Scheduler | APScheduler (hourly background jobs) |
| i18n | Custom Language Context (EN / HI / MR) |

---

## 📁 Project Structure

```
Smart-Agriculture/
├── backend/
│   ├── main.py                           # FastAPI app entry point
│   ├── requirements.txt                  # Python dependencies
│   ├── .env.example                      # Environment variables template
│   ├── database/
│   │   ├── base.py                       # SQLAlchemy engine & session
│   │   └── models.py                     # DB models (UserInput, FarmingPlan, Task, Alert)
│   ├── models/
│   │   ├── schemas.py                    # Pydantic request/response schemas
│   │   ├── crop_rf_model.pkl             # Trained Random Forest crop model
│   │   ├── best_cnn_phase1.h5            # Trained CNN disease detection model
│   │   └── ann_fertilizer_model.h5       # Trained ANN fertilizer model
│   ├── routes/
│   │   └── api.py                        # All API endpoints
│   ├── services/
│   │   ├── ml_service.py                 # ML model inference (crop, disease, fertilizer)
│   │   ├── gemini_service.py             # Groq LLaMA farming plan + chat generation
│   │   ├── crop_profiles.py              # 22-crop agronomic knowledge base
│   │   ├── weather_service.py            # Real-time weather + geocoding + severity check
│   │   ├── maharashtra_crop_service.py   # Maharashtra regional crop knowledge base
│   │   └── sms_service.py               # Twilio SMS alert service
│   └── scheduler/
│       └── jobs.py                       # Hourly weather monitoring job
├── frontend/
│   ├── src/
│   │   ├── App.jsx                       # Router + Navbar
│   │   ├── pages/
│   │   │   ├── InputPage.jsx             # Soil data + location input
│   │   │   ├── RecommendationPage.jsx    # ML crop recommendations (selectable cards)
│   │   │   ├── Dashboard.jsx             # Crop-specific day-by-day farming plan
│   │   │   ├── DiseaseDetection.jsx      # Leaf image upload + CNN diagnosis
│   │   │   ├── AlertsPage.jsx            # Live weather + SMS registration + alerts
│   │   │   ├── FertilizerPage.jsx        # ANN fertilizer recommendation
│   │   │   └── VoiceAssistantPage.jsx    # Voice-based farming assistant
│   │   ├── components/
│   │   │   ├── ChatBot.jsx               # Floating multilingual chatbot
│   │   │   ├── VoiceAssistant.jsx        # Voice input component
│   │   │   └── Toast.jsx                 # Notification toasts
│   │   └── i18n/
│   │       ├── LanguageContext.jsx        # Language state provider
│   │       └── translations.js           # EN / HI / MR translations
├── model/
│   ├── PEC_Project.ipynb                 # Model training notebook
│   └── README.md                         # Model documentation
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Node.js 18+
- Git

### 1. Clone the repository
```bash
git clone https://github.com/krishnarajputdev/Smart-Agriculture.git
cd Smart-Agriculture
```

### 2. Backend Setup
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
pip install python-multipart pandas scikit-learn joblib
```

### 3. Train the Crop Model
The Random Forest model needs to be trained once before running:
```bash
python -c "
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib, os

df = pd.read_csv('../model/Crop_recommendation.csv')
X = df[['N','P','K','temperature','humidity','ph','rainfall']]
y = df['label']
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)
os.makedirs('models', exist_ok=True)
joblib.dump(model, 'models/crop_rf_model.pkl')
print('Model saved successfully')
"
```

### 4. Configure Environment Variables
```bash
cp .env.example .env
```
Edit `.env` and fill in:
```env
GROQ_API_KEY=your_groq_api_key_here
TWILIO_ACCOUNT_SID=your_twilio_account_sid        # optional
TWILIO_AUTH_TOKEN=your_twilio_auth_token          # optional
TWILIO_FROM_NUMBER=+1234567890                    # optional
ALERT_PHONE_NUMBERS=+919876543210                 # optional
```

- **Groq API key**: Get free at [console.groq.com](https://console.groq.com) — instant, no credit card
- **Twilio**: Optional — only needed for SMS alerts. Free trial at [twilio.com](https://twilio.com/try-twilio)
- **Weather API**: No key needed — uses free Open-Meteo API

### 5. Run the Backend
```bash
cd backend
python -m uvicorn main:app --reload --port 8000
```
Backend runs at `http://localhost:8000`
API docs at `http://localhost:8000/docs`

You should see:
```
✅ Crop RF model loaded
✅ Disease CNN model loaded
✅ Fertilizer ANN model loaded
INFO: Uvicorn running on http://127.0.0.1:8000
```

### 6. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Frontend runs at `http://localhost:5173`

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/input` | Save soil + location data |
| `GET` | `/recommend?input_id=1` | Get ML crop recommendations + regional crops |
| `POST` | `/generate-plan?input_id=1` | Generate crop-specific AI farming plan |
| `GET` | `/weather?location=Nashik` | Get real-time weather for any city |
| `POST` | `/disease-detect` | Upload leaf image for disease detection |
| `GET` | `/alerts` | Get all weather and AI alerts |
| `POST` | `/register-phone?phone=+91...` | Register phone for SMS alerts |
| `POST` | `/chat` | Multilingual farming chatbot |
| `POST` | `/fertilizer-recommend` | ANN fertilizer recommendation |
| `GET` | `/tasks` | Get all farming tasks |

---

## 🌱 Crop Knowledge Base

Crop-specific agronomic profiles built into the system for accurate, differentiated farming plans:

| Crop | Duration | Key Feature |
|------|----------|-------------|
| Wheat | 120 days | 5 critical irrigations, line sowing |
| Rice | 150 days | Nursery + transplanting, standing water |
| Maize | 90 days | Tasseling irrigation most critical |
| Cotton | 180 days | Bt hybrid, bollworm monitoring |
| Sugarcane | 365 days | Ratoon possible, 25–30 irrigations |
| Soybean | 100 days | Rhizobium inoculation mandatory |
| Groundnut | 120 days | Gypsum at pegging critical |
| Tur (Pigeon Pea) | 180 days | Drought tolerant, wilt resistance |
| Chickpea | 110 days | Minimal irrigation, excess causes no pods |
| Onion | 150 days | Stop irrigation 15 days before harvest |
| Tomato | 150 days | Calcium spray prevents BER |
| Potato | 90 days | Hilling mandatory, Late Blight risk |
| Banana | 365 days | Tissue culture preferred |
| Mango | 365 days | Hopper control at flowering critical |
| Grapes | 365 days | Bahar treatment timing critical |
| + 7 more | varies | Mustard, Bajra, Jowar, Orange, Coffee, Jute, Lentil |

---

## 🌍 Maharashtra Districts Supported

| Region | Districts |
|--------|-----------|
| Konkan | Ratnagiri, Sindhudurg, Raigad, Palghar |
| Nashik Region | Nashik, Dhule, Jalgaon |
| Pune Region | Pune, Ahmednagar, Satara, Solapur, Sangli, Kolhapur |
| Vidarbha | Nagpur, Amravati, Wardha, Yavatmal, Akola |
| Marathwada | Chhatrapati Sambhajinagar, Latur, Nanded, Beed, Dharashiv |

---

## 🏷️ GI-Tagged Crops Covered

| Crop | Region |
|------|--------|
| Alphonso (Hapus) Mango | Ratnagiri, Sindhudurg |
| Nagpuri Mandarin Orange | Nagpur, Amravati |
| Jalgaon Banana | Jalgaon |
| Sangli Turmeric | Sangli |
| Poona Fig (Anjeer) | Pune (Purandar) |
| Palghar Chikoo (Sapota) | Palghar (Dahanu) |

---

## 📱 SMS Alert Triggers

| Condition | Threshold |
|-----------|-----------|
| 🌩️ Thunderstorm | WMO code 95/96/99 |
| 🌧️ Heavy rainfall | > 10 mm/hr |
| 🌡️ Extreme heat | > 42°C |
| 💨 Strong winds | > 50 km/h |
| 💧 High humidity | > 90% (fungal disease risk) |

---

## 👨‍💻 Authors

- **Krishna Rajput** — [@krishnarajputdev](https://github.com/krishnarajputdev)

---

## 📄 License

This project is licensed under the MIT License.

---

*Built with ❤️ for Indian farmers*
