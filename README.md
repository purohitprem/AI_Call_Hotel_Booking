# 🏨 Heritage Hotel – AI Voice Booking System

An AI-powered voice-based hotel room booking system built using **Python, Flask, Twilio, Google Gemini (2.5 Flash Lite)**, and **Supabase**.

Customers can call a Twilio phone number and book hotel rooms through natural voice conversation.  
The system intelligently collects booking details step by step and stores confirmed bookings in the database.

---

## 🚀 Features

- 📞 Voice-based hotel booking using **Twilio**
- 🧠 AI-powered conversation using **Google Gemini 2.5 Flash Lite**
- 🗄️ Persistent conversation state & bookings stored in **Supabase**
- 🔁 Handles partial / unordered user input
- 🧪 Easy local & trial testing using **Cloudflared**
- ☁️ Ready for deployment on **Vercel / any server**

---

## 🧠 How the Project Works (High-Level Flow)

1. A customer calls the **Twilio phone number**
2. Twilio hits the `/voice` endpoint
3. The system says:
   > “Welcome to Heritage Hotel. Please tell us your name, room type, number of rooms, check-in date and number of days.”
4. User speaks naturally (any order, any combination)
5. Speech is converted to text by Twilio
6. Text is sent to **Gemini 2.5 Flash Lite**
7. Gemini returns structured **JSON data**
8. The backend:
   - Stores conversation state in Supabase
   - Asks only for missing details
9. Once all details are collected:
   - Booking is saved in Supabase
   - Call ends with a confirmation message

---

## 🏨 Hotel Configuration (Current)

- **Hotel Name:** Heritage Hotel
- **Room Types:** Normal, Deluxe, Suite
- **Rooms Available:**
  - Normal: 100
  - Deluxe: 10
  - Suite: 20

> (Room availability logic can be added later.)

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Voice API:** Twilio
- **AI Model:** Google Gemini 2.5 Flash Lite
- **Database:** Supabase (PostgreSQL)
- **Tunneling (Trial):** Cloudflared
- **Deployment:** Vercel / Any Linux server

---

## 🔑 Prerequisites

Before running this project, you need:

### 1️⃣ Twilio Account
- Create account: https://www.twilio.com
- Buy a phone number
- Enable **Voice**
- You will need:
  - `TWILIO_ACCOUNT_SID`
  - `TWILIO_AUTH_TOKEN`

---

### 2️⃣ Google Gemini API Key
- Create API key from Google AI Studio
- Enable **Gemini API**
- Model used: **gemini-2.5-flash-lite**

---

### 3️⃣ Supabase Account
- Create project: https://supabase.com
- Copy:
  - Project URL
  - **Service Role Key** (important)

---

## 🗄️ Database Setup (IMPORTANT)

This project uses **Supabase PostgreSQL**.

### Step 1: Open Supabase Dashboard
- Go to **SQL Editor**

### Step 2: Run the migration file

Copy and run the content of:
supabase/migrations/001_init.sql

This will create:
- `call_sessions` → stores conversation state
- `bookings` → stores confirmed bookings

✅ No manual table creation needed.

---

## ⚙️ Environment Variables

Create a `.env` file in the project root.

### `.env` structure:

```env
# Twilio
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=xxxxxxxxxxxxxxxx
TWILIO_PHONE_NUMBER=+1XXXXXXXXXX

# Gemini
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXX

# Supabase
SUPABASE_URL=https://xxxx.supabase.co
SUPABASE_SERVICE_ROLE_KEY=eyJhbGciOi...

```

## 📦 Install Dependencies

Make sure you have **Python 3.10+** installed.

Install all required Python dependencies using:

```bash
pip install -r requirements.txt

## ▶️ Run the Server Locally

To start the Flask server locally, run the following command from the project root:

```bash
flask --app api/index.py run --port 5000
```

## 📄 License

This project is licensed under the **MIT License**.