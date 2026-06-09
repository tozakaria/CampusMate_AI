# CampusMate AI

CampusMate AI is an AI-powered university support assistant designed to help students with common admission, application, SFC, and registration-related queries.

The project provides a chatbot-style interface where students can ask questions and receive relevant responses based on supported university service categories.

## Project Purpose

CampusMate AI aims to simplify academic support by helping students and applicants with admission, application help, SFC, and registration-related queries through a fast and user-friendly digital assistant.

The system is designed to answer common questions, guide users in admission-related processes, support application assistance, and help with email query handling by providing response suggestions. Its purpose is to reduce confusion for students, lower repetitive workload for university staff, and improve the speed and consistency of academic support services.

## Main Features

* Chatbot interface for student queries
* Admission and application help
* SFC and registration-related query handling
* Basic keyword-based intent recognition
* Application eligibility checking
* Document upload interface
* Application preview screen
* Simple frontend interface using HTML, CSS, and JavaScript
* Backend API using Flask
* Dataset-based response support using Excel files
* Organized project structure for future AI/ML improvement

## Supported Query Categories

### 1. Admission / Application Help

Examples:

* How can I apply for admission?
* What documents are required?
* How do I upload my documents?
* What should I do if my application is incomplete?

### 2. SFC / Registration

Examples:

* How can I ask about fee-related issues?
* Where should I contact SFC?
* How can I ask about registration problems?
* What should I do if my registration is not confirmed?

### 3. Application Eligibility

Examples:

* Check student eligibility based on program
* Validate basic qualification and percentage
* Provide guidance according to selected program and background

## Technologies Used

* Python
* Flask
* Flask-CORS
* Pandas
* OpenPyXL
* HTML
* CSS
* JavaScript
* JSON
* Basic NLP / keyword-based intent recognition

## How It Works

1. The user enters a question in the chatbot.
2. The frontend sends the question to the Flask backend.
3. The backend checks the question using supported keywords and intent logic.
4. The system identifies the most relevant category.
5. A suitable response is returned to the user.
6. For application assistance, the system checks basic student information and provides eligibility guidance.
7. Dataset files are used to support chatbot responses and application-related assistance.

## Project Structure

```txt
CampusMate_AI/
│
├── Backend/
│   ├── app.py
│   ├── campusmate_ai.py
│   ├── requirements.txt
│
├── Dataset/
│   ├── CampusMate_Day4_Labeled_Query_Samples.xlsx
│   ├── CampusMate_Day7_Response_Generation.xlsx
│   ├── CampusMate_Day8_Application_Assistance.xlsx
│   ├── CampusMate_Day9_Email_Support_Assistance.xlsx
│   └── CampusMate_Knowledge_Base.xlsx
│
├── Frontend/
│   └── campusmate.html
│
├── Screenshots/
│   ├── chat-working.png
│   ├── application-eligibility-check.png
│   ├── backend-running.png
│   ├── document-upload.png
│   └── application-preview.png
│
├── .gitignore
└── README.md
```

## Screenshots

### Chatbot Working
<img width="960" height="413" alt="Chat_working" src="https://github.com/user-attachments/assets/1b988e98-b92b-44be-bb8d-fb0d4f4dd2dc" />

### Application Eligibility Check
<img width="761" height="353" alt="Application_eligibility_check" src="https://github.com/user-attachments/assets/18a89d76-e65e-4261-ade4-7ec4181a8d0b" />

### Backend Running
<img width="395" height="209" alt="Backend_running" src="https://github.com/user-attachments/assets/c575ecdd-cd4f-4a2f-a152-7cce0c89f624" />

### Document Upload
<img width="762" height="208" alt="04_Document_upload" src="https://github.com/user-attachments/assets/3a002d77-6eba-43b5-9c47-eb7ff3b2bded" />

### Application Preview
<img width="358" height="195" alt="Application_preview" src="https://github.com/user-attachments/assets/e25e3a7c-4027-46af-b988-41eb8812e10a" />

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/tozakaria/CampusMate_AI.git
```

### 2. Go to Backend Folder

```bash
cd CampusMate_AI/Backend
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run Flask Backend

```bash
python app.py
```

### 5. Open Frontend

Open the following file in browser:

```txt
Frontend/campusmate.html
```

## Backend API

The Flask backend runs locally and provides chatbot support through the backend API.

Example backend running message:

```json
{
  "endpoint": "/ask",
  "message": "CampusMate backend is running"
}
```

## Future Improvements

* Add NLP-based intent classification
* Add database integration
* Add admin panel for managing responses
* Add email integration for SFC support
* Improve document upload validation
* Add authentication for admin users
* Deploy the project online
* Improve chatbot responses using machine learning models

## What I Learned

Through this project, I learned how frontend and backend systems communicate, how Flask APIs work, and how chatbot-based support systems can be designed for real academic support problems.

I also learned how to organize a software project, use datasets for response handling, build a simple AI-based assistant, and present a working MVP in a professional way.

## Author

Developed by Zakaria Shahid as part of an AI course project.
