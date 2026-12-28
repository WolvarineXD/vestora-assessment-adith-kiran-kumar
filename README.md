# Enquiry Management System

## Overview

The Enquiry Management System is a full-stack application that manages customer enquiries and identifies duplicate enquiries belonging to the same person.

It identifies whether two enquiries belong to the same person by comparing their phone numbers or email addresses. It also handles indirect matches, where one enquiry is connected to another through a shared phone number or email.

## Features

- Read enquiry records from a CSV file.
- Identify duplicate enquiries using phone numbers and email addresses.
- Normalize phone numbers by removing spaces, dashes, country codes, and leading zeros.
- Normalize email addresses by removing extra spaces and converting them to lowercase.
- Identify connected enquiries, including indirect matches.
- Count the total number of distinct people.
- Find the largest group of enquiries belonging to the same person.
- Count people who have enquired about multiple brands.
- Search for an enquiry and retrieve all related enquiries.
- Display the reason for each match, such as phone or email.

## Technologies Used

**Backend**
- Python
- FastAPI

**Frontend**
- React
- TypeScript
- Vite

**Testing**
- Pytest

## Project Structure

```text
Enquiry-Management-System/
│
├── backend/
│   ├── main.py
│   ├── logic.py
│   ├── test_logic.py
│   └── enquiries.csv
│
├── frontend/
│   ├── src/
│   │   └── App.tsx
│   ├── package.json
│   └── ...
│
├── .gitignore
└── README.md
```

## Duplicate Detection Logic

The application considers two enquiries to belong to the same person if:

1. Their normalized phone numbers match.
2. Their normalized email addresses match.

Either condition is sufficient to establish a match.

Names are not used for duplicate detection, and blank phone numbers or email addresses are not considered matches.

The application also supports indirect matching. For example, if Enquiry A matches Enquiry B, and Enquiry B matches Enquiry C, all three enquiries are considered to belong to the same person.

Breadth-First Search (BFS) is used to retrieve all connected enquiries and identify why each enquiry was matched.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/enquiries/count` | Returns the total number of distinct people. |
| GET | `/enquiries/largest-group` | Returns the largest group of related enquiries. |
| GET | `/enquiries/multi-brand` | Returns the number of people who enquired about multiple brands. |
| GET | `/enquiries/{enquiry_id}/matches` | Returns all enquiries connected to the given enquiry ID and their matching reasons. |

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd Enquiry-Management-System
```

### 2. Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install fastapi uvicorn pytest
```

Start the backend server:

```bash
uvicorn main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open another terminal and navigate to the frontend folder:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the frontend:

```bash
npm run dev
```

The frontend will run at:

```text
http://localhost:5173
```

## Running Tests

Navigate to the backend folder and run:

```bash
pytest -v
```

## Input Data

The application reads enquiry records from `enquiries.csv`.

The CSV file should contain the following columns:

```text
enquiry_id, received_at, name, phone, email, brand
```

Each row represents one customer enquiry.

---

## Author

Adith Kiran Kumar
