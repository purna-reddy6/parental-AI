


# Parental AI

## Overview

Parental AI is an AI-powered parental control system designed to analyze content and identify whether it is safe or potentially harmful for children. The project aims to provide parents with insights into content consumed by children and eventually recommend educational and age-appropriate content.

Current implementation includes:

* FastAPI backend setup
* REST API endpoints
* Swagger UI documentation
* Basic text content analysis pipeline
* Modular project architecture for future AI integrations

---

## Project Structure

```text
parental-ai/
│
├── backend/
│   ├── app.py
│   ├── config.py
│   │
│   ├── api/
│   │   ├── routes.py
│   │   └── schemas.py
│   │
│   ├── models/
│   │   ├── text_classifier.py
│   │   ├── image_classifier.py
│   │   ├── recommendation.py
│   │   └── age_predictor.py
│   │
│   ├── services/
│   │   ├── moderation_service.py
│   │   ├── scoring_service.py
│   │   └── report_service.py
│   │
│   ├── database/
│   │   ├── db.py
│   │   └── models.py
│   │
│   └── utils/
│       └── helpers.py
│
├── frontend/
│
├── datasets/
│
├── requirements.txt
│
└── README.md
```

---

## Features Implemented

### Backend API

Built using FastAPI.

Available endpoints:

#### Root Endpoint

```http
GET /
```

Returns application status.

Example Response:

```json
{
  "message": "Parental AI Running"
}
```

---

#### Content Analysis Endpoint

```http
POST /analyze
```

Accepts text input and returns moderation results.

Example Request:

```json
{
  "text": "I love science and mathematics"
}
```

Example Response:

```json
{
  "status": "SAFE"
}
```

---

## Technology Stack

### Backend

* Python 3.10+
* FastAPI
* Uvicorn

### Planned AI Technologies

* Transformers
* BERT / Toxic-BERT
* Vision Transformers (ViT)
* CLIP

### Database (Planned)

* PostgreSQL
* SQLAlchemy

### Frontend (Planned)

* React
* HTML/CSS
* Chart.js

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd parental-ai
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### macOS/Linux

```bash
source venv/bin/activate
```

#### Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI server:

```bash
python -m uvicorn backend.app:app --reload
```

Server will be available at:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Current Progress

Completed:

* Project architecture setup
* FastAPI application setup
* API routing
* Swagger integration
* Basic moderation workflow

In Progress:

* PostgreSQL integration
* Report storage
* Toxic content classification

Planned:

* Image moderation
* Video moderation
* Age suitability prediction
* Educational content recommendation engine
* Parent dashboard
* Analytics and reporting system

---

## Future Scope

The final system will:

* Detect toxic and abusive content
* Analyze images and videos
* Predict age-appropriate content
* Recommend educational content
* Store activity reports
* Provide parental analytics dashboard
* Support AI-driven content filtering and monitoring

---

## Author

Purna Reddy

B.Tech (AI & ML)

AI-Powered Parental Control System Project

# parental-AI

