<p align="center">
  <img src="https://files.catbox.moe/xt0a33.png" alt="Adhikar AI Banner" width="100%" />
</p>

# ⚖️ Adhikar AI (अधिकार AI) — Indian Citizen Legal Shield & Welfare Radar

**Adhikar AI** is a comprehensive, full-stack civic intelligence and legal defense platform designed for Indian citizens. It unifies codified Indian statutory law, real-time legal news, automated RTI and consumer court petition generators, criminal defense zero-FIR drafting (under BNSS / BNS 2023), voice-assisted form filling, and welfare scheme eligibility discovery.

---

## 🏛️ System Architecture & Workflow Diagrams

### 1. High-Level System Architecture Diagram

```
+---------------------------------------------------------------------------------------------------+
|                                      CITIZEN / USER (BROWSER)                                     |
|   - Zero-FIR & Police Shield  - Consumer Court Notice  - RTI Appeal Wizard  - Welfare Discovery  |
|   - Statutory Claim Calc      - Live Legal Radar       - Voice Form-Filler  - Acts Codex Search   |
+-------------------------------------------------+-------------------------------------------------+
                                                  |  HTTP / REST APIs (Port 3000)
                                                  v
+---------------------------------------------------------------------------------------------------+
|                                  EXPRESS FULL-STACK SERVER (server.ts)                            |
|                                                                                                   |
|  +---------------------------+  +-------------------------------+  +---------------------------+  |
|  |     Request Router        |  |   Resilient AI Pipeline Engine|  |   Codified Law Database   |  |
|  | - /api/live-legal-updates |  |   - Primary: Gemini 3.7 Flash |  |   - 450+ Codified Acts    |  |
|  | - /api/acts/search        |  |   - Secondary: Groq Llama 70B |  |   - 1,850+ Welfare Schemes|  |
|  | - /api/calculate-claim    |  |   - Multi-model retry/fallback|  |   - Supreme Court Rulings |  |
|  | - /api/police/zero-fir    |  |   - In-memory response cache  |  |   - Bureaucracy Templates |  |
|  +---------------------------+  +-------------------------------+  +---------------------------+  |
+-------------------+-----------------------------+-------------------------------+-----------------+
                    |                             |                               |
                    v                             v                               v
        +-----------------------+     +-----------------------+       +-----------------------+
        |   Google Gemini API   |     |    Groq Cloud SDK     |       |   Firebase Firestore  |
        | (Gemini 3.7 / 3.1)    |     | (Llama 3.3 70B Vers.) |       |  (User Profiles/SOS)  |
        +-----------------------+     +-----------------------+       +-----------------------+
```

---

### 2. Citizen Request & Resilient AI Failover Flowchart

```
       [ Citizen Enters Legal Query / Claim / RTI / Police Incident ]
                                     |
                                     v
                        [ Check In-Memory Cache ]
                               /          \
                     (Hit)   /              \ (Miss)
                           v                  v
                 [ Return Cached JSON ]   [ Try Primary Engine: Gemini 3.7 Flash ]
                                                      |
                                          +-----------+-----------+
                                          |                       |
                                      (Success)             (503 / 429 Error)
                                          |                       |
                                          v                       v
                              [ Send Validated Response ]  [ Auto-Retry w/ Backoff ]
                                                                  |
                                                      +-----------+-----------+
                                                      |                       |
                                                  (Success)             (Fail / Unavailable)
                                                      |                       |
                                                      v                       v
                                           [ Send Validated Response ] [ Cascade to Groq Llama-3.3 70B ]
                                                                              |
                                                                  +-----------+-----------+
                                                                  |                       |
                                                              (Success)             (All APIs Down)
                                                                  |                       |
                                                                  v                       v
                                                       [ Send Validated Response ] [ Offline Statutory Fallback ]
```

---

### 3. Legal Claim & Statutory Interest Calculation Flow

```
+-----------------------------------------------------------------------------------------------+
| INPUT PARAMETERS:                                                                             |
| - Claim Type (RERA Delay / Gratuity / Tenant Deposit / Consumer Refund / Withheld Salary)     |
| - Principal Amount (₹)  |  Start Date / Delay Duration  |  Monthly Basic + DA Salary          |
+-----------------------------------------------+-----------------------------------------------+
                                                |
                                                v
+-----------------------------------------------------------------------------------------------+
| STATUTORY CALCULATION LOGIC:                                                                  |
|                                                                                               |
|  • RERA Section 18:                                                                           |
|    Principal + [ Principal × (SBI MCLR + 2%) × (Months Delayed / 12) ] + Mental Agony Damages |
|                                                                                               |
|  • Payment of Gratuity Act 1972:                                                              |
|    [ (15 × Last Drawn Basic + DA × Years of Service) / 26 ] + (10% p.a. for >30-day delay)   |
|                                                                                               |
|  • Consumer Protection Act 2019:                                                              |
|    Refund Principal + (9% to 18% Statutory Delay Interest) + Litigation / Notice Cost         |
|                                                                                               |
|  • RTI Act Section 20(1):                                                                     |
|    ₹250/day deduction from PIO's personal salary up to maximum cap of ₹25,000                 |
+-----------------------------------------------+-----------------------------------------------+
                                                |
                                                v
+-----------------------------------------------------------------------------------------------+
| OUTPUT:                                                                                       |
|  1. Itemized Statutory Breakdown (Principal, Delay Interest, Damages, Notice Costs)          |
|  2. Total Admissible Legal Claim (₹)                                                          |
|  3. Competent Court / Forum (District / State / National Commission / RERA Authority)        |
|  4. One-Click Printable Formal Legal Claim Sheet (.PDF)                                       |
+-----------------------------------------------------------------------------------------------+
```

---

## 🚀 Key Features

| Feature | Statutory Basis | Citizen Benefit |
| :--- | :--- | :--- |
| **🚨 Live Legal Radar** | Gazette Notifications & SC Orders | Real-time gazette, scheme and court updates synced every 3 min |
| **🛡️ Police Shield & Zero-FIR** | Sec 173 BNSS / Sec 154 CrPC | File FIR at ANY station without jurisdiction refusal |
| **⚖️ Consumer Court Builder** | Consumer Protection Act, 2019 | 15-day formal legal notice & e-Daakhil jurisdiction calculation |
| **📜 RTI Application Wizard** | RTI Act 2005 (Sec 6 & 19) | 30-day PIO reply tracking & 48-hr life/liberty urgency |
| **🔍 Statutory Codex Search** | Codified Acts of India | Live AI statutory section breakdowns and landmark precedents |
| **💰 Claim & Interest Calculator** | Sec 18 RERA / Gratuity Act | Computes SBI MCLR + 2% delay interest & exports formal PDF |
| **🏛️ Welfare Schemes Discovery** | 1,850+ Central & State Schemes | Direct benefit and eligibility assessment in seconds |
| **🗣️ Voice Form-Filler & Decoder** | Plain-Language AI | Translates complex government notices and assists form submission |

---

## 💻 Running Locally on Your PC

### 1. Prerequisites
- **Node.js** (v18 or v20 LTS recommended): [Download Node.js](https://nodejs.org/)
- **npm** (bundled with Node.js)
- **Git** (optional): [Download Git](https://git-scm.com/)

---

### 2. Installation

1. Clone or extract the project repository into your local directory:
   ```bash
   cd adhikar-ai
   ```

2. Install all dependencies:
   ```bash
   npm install
   ```

---

### 3. Environment Configuration

Create a `.env` file in the project root:

```env
# Optional: Gemini API Key for dynamic statutory drafting & legal synthesis
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: Groq API Key for high-speed Llama-3.3-70b-versatile inference
GROQ_API_KEY=your_groq_api_key_here
```

> **Note**: The application includes built-in offline databases, codified statutes, and fallback response engines, allowing local execution even without external API keys.

---

### 4. Running Development Server

Start the local development server:

```bash
npm run dev
```

Open your browser and navigate to:
👉 **`http://localhost:3000`**

---

### 5. Production Build & Start

To test the bundled standalone build:

```bash
# Compile Vite client and bundle the Express backend into dist/server.cjs
npm run build

# Start the bundled server
npm start
```

---

## 🛠️ Tech Stack

- **Frontend**: React 18, TypeScript, Tailwind CSS, Motion (framer-motion), Lucide Icons, jsPDF.
- **Backend / Server**: Node.js, Express, tsx, esbuild.
- **AI & Reasoning**: `@google/genai` (Gemini 3.7 Flash, Gemini 3.1 Flash Lite) & Groq Cloud SDK (`llama-3.3-70b-versatile`).
- **Persistence**: Firebase Firestore & client-side encrypted state store.

---

## 📄 License
This project is open-source and built for civic empowerment and legal literacy in India.
