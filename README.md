# NLP Web Application

> An interactive Natural Language Processing (NLP) web application built with Python and Flask, featuring user authentication and AI-powered Named Entity Recognition.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask" alt="Flask">
  <img src="https://img.shields.io/badge/NLP-Text%20Processing-purple" alt="NLP">
  <img src="https://img.shields.io/badge/Status-Development-orange" alt="Status">
</p>

---

## Overview

The **NLP Web Application** is a web-based platform designed to demonstrate practical Natural Language Processing capabilities through a simple and interactive interface.

The application allows users to create accounts, securely access their profiles, and perform Named Entity Recognition (NER) on text using an external NLP API.

It combines Python-based backend development, Flask routing, user authentication, database operations, and AI-powered text processing.

## Features

### User Authentication
- User registration.
- Login functionality.
- Email-based account identification.
- Duplicate email checking.
- Session-based authentication.
- Protected application pages.

### Natural Language Processing
- Named Entity Recognition (NER).
- Text input and processing.
- AI-powered entity extraction.
- Integration with the ParallelDots NLP API.
- Display of NLP processing results.

### Web Interface
- Interactive web pages.
- Login and registration interfaces.
- User profile page.
- Dedicated NER interface.
- Flask-powered page rendering.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web application framework |
| HTML5 | Web page structure |
| CSS3 | User interface styling |
| JavaScript | Frontend interactions |
| ParallelDots API | NLP and Named Entity Recognition |
| Database module | User data operations |
| JSON | User-related data storage |

## Project Structure

```text
nlp-web-app/
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── profile.html
│   └── ner.html
│
├── app.py              # Main Flask application
├── api.py              # NLP API integration
├── db.py               # Database operations
├── main.py             # Additional application entry point
├── settings.cfg        # Application configuration
├── users.json          # User-related JSON data
│
└── README.md           # Project documentation
```

## Installation and Setup

Follow these steps to run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Tiwari-249/nlp-web-app.git
```

### 2. Navigate to the Project Directory

```bash
cd nlp-web-app
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install flask paralleldots
```

If your project includes a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

### 6. Configure API Credentials

Obtain your ParallelDots API credentials and configure the API key through environment variables.

Do not publish API keys or passwords in your source code.

### 7. Run the Application

```bash
python app.py
```

### 8. Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

## How to Use

1. Open the application in your browser.
2. Create a new account using the registration page.
3. Log in with your registered credentials.
4. Access your user profile.
5. Navigate to the Named Entity Recognition (NER) section.
6. Enter or paste text into the input field.
7. Submit the text for processing.
8. View the extracted entities returned by the NLP API.

## Application Workflow

```text
        User
         |
         v
    Web Interface
         |
         v
  Registration / Login
         |
         v
  Session Authentication
         |
         v
     User Profile
         |
         v
   Enter Text for NER
         |
         v
    Flask Backend
         |
         v
   ParallelDots API
         |
         v
  Entity Recognition
         |
         v
   Display Results
```

## Future Improvements

Potential enhancements for future versions include:

- Sentiment Analysis.
- Emotion Detection.
- Text Summarization.
- Keyword Extraction.
- Part-of-Speech Tagging.
- Language Detection.
- Text Classification.
- Document Analysis.
- Interactive NLP analytics dashboard.
- Improved authentication and password security.
- Support for multiple languages.
- Deployment on cloud platforms.

## Security Considerations

- Store API credentials in environment variables.
- Never commit API keys or passwords to GitHub.
- Use password hashing instead of storing plain-text passwords.
- Configure a secure Flask secret key.
- Use HTTPS when deploying publicly.
- Validate and sanitize user inputs.

## Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork this repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push your branch.
5. Submit a Pull Request.

## Author

**Himanshu Tiwari**

GitHub: [@Tiwari-249](https://github.com/Tiwari-249)

<p align="center">
  <b>Built with Python, Flask and Natural Language Processing</b>
</p>
