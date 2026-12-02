# 🚀 CareerPilot AI
### Discover Your Path. Design Your Future.

<p align="center">
  **An AI-Powered Career Guidance Web Application**
</p>

<p align="center">
  Helping students explore opportunities, understand their interests, and make smarter career decisions.
</p>

---

##  About The Project

Choosing the right career after school can be confusing. Students often struggle to identify their interests, understand available career options, and decide which direction to follow.

**CareerPilot AI** is designed to make this journey easier.

It is an AI-powered career guidance platform that provides students with a digital space to explore career opportunities, manage their academic profiles, and interact with an AI career assistant.

The application combines a modern web interface, Python-based backend, SQLite database, and AI integration using Ollama and Llama 3.2.

Our vision is simple:

**To turn career confusion into career clarity.**

---

## 🎯 Project Objectives

- Help students explore different career opportunities.
- Provide AI-powered assistance for career-related questions.
- Allow students to maintain their academic profiles.
- Make career exploration accessible through a simple web interface.
- Maintain individual student chat histories.
- Build a centralized platform for career guidance.
- 
---
## ✨ Features

### 👤 1. Student Authentication
- Student registration and login.
- Password hashing for safer password storage.
- Login session management.
- Protected student pages.

### 📊 2. Student Dashboard
- Personalized student dashboard.
- Easy navigation between application sections.
- Access to student features after login.

### 📝 3. Profile Management
- Manage personal information.
- Store academic class and stream details.
- Maintain student interests.
- Update profile information.

### 🤖 4. AI Career Assistant
- Interactive AI-powered chat interface.
- Ask career-related questions.
- Receive AI-generated guidance.
- Uses the Llama 3.2 model through Ollama.

### 💬 5. Chat History Management
- Save user messages and AI responses.
- Retrieve previous conversations.
- Associate conversations with individual student accounts.
- Clear saved chat history.

### 🧭 6. Career Explorer
- Dedicated career exploration section.
- Designed to help students discover different career possibilities.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Webpage structure |
| CSS3 | Styling and visual design |
| JavaScript | Interactive frontend functionality |
| Bootstrap | Responsive UI components |
| Python | Backend programming |
| Flask | Web application framework |
| Flask-Login | User authentication and sessions |
| Flask-SQLAlchemy | Database interaction |
| SQLite | Data storage |
| Werkzeug | Password hashing and verification |
| Ollama | Local AI model execution |
| Llama 3.2 | AI-generated responses |
| Gunicorn | Production WSGI server |
| Render | Web application hosting |
| Git & GitHub | Version control and source code management |

---

## 🏗️ System Architecture

CareerPilot AI follows a client-server architecture in which the frontend communicates with the Python backend, while the backend interacts with the database and AI model.

```text
             STUDENT
                |
                v
       FRONTEND INTERFACE
       HTML | CSS | Bootstrap
          JavaScript
                |
                v
        FLASK BACKEND
          Python
                |
         +------+------+
         |             |
         v             v
      DATABASE      AI SERVICE
      SQLite        Ollama
         |             |
         v             v
     Student       Llama 3.2
     Records       AI Response
         |             |
         +------+------+
                |
                v
        RESPONSE TO USER
```

---

## 💻 How We Developed CareerPilot AI

The development process was divided into different stages.

### Phase 1: Planning and Design

First, we identified the problem faced by students while choosing their careers.

We planned the application around the following main modules:

- Student authentication.
- Student dashboard.
- Profile management.
- AI career assistant.
- Career exploration.
- Database management.

The goal was to create a simple and student-friendly interface.

### Phase 2: Frontend Development

The frontend was developed using HTML, CSS, Bootstrap, and JavaScript.

**HTML5** was used to create the structure of webpages, including forms, navigation bars, buttons, and content sections.

**CSS3** was used to design the application, including layouts, colors, spacing, typography, and visual elements.

**Bootstrap** helped create responsive components and maintain a consistent interface.

**JavaScript** was used to handle user interactions, especially sending messages, receiving AI responses, updating chat content, and clearing chat history.

### Phase 3: Backend Development

The backend was developed using Python and Flask.

Flask connects the frontend with the database and AI service.

The backend handles:

- Registration and login requests.
- Authentication and session management.
- Student profile operations.
- Application routes.
- AI chat API requests.
- Chat history storage and deletion.

The Flask application is initialized through the application factory structure.

### Phase 4: Database Development

SQLite was selected as the database because it is lightweight and suitable for a small academic web application.

Flask-SQLAlchemy was used as the Object Relational Mapper (ORM).

Two important database models were created:

**User Model**

Stores student information such as:

- ID
- Name
- Email
- Password hash
- Class
- Stream
- Interests

**ChatMessage Model**

Stores conversation information such as:

- Message ID
- User ID
- Role
- Message content
- Creation timestamp

**Database Relationship**

The User and ChatMessage models follow a one-to-many relationship.

One student can have multiple chat messages. The `user_id` foreign key connects each message to its respective student.

This helps maintain separate chat histories for different users.

### Phase 5: AI Integration

One of the main features of CareerPilot AI is its AI-powered career assistant.

We integrated an existing Llama 3.2 model using Ollama.

The AI integration works through the following process:

1. The student enters a career-related question.
2. JavaScript sends the message to the Flask backend.
3. Flask processes the request.
4. The backend communicates with the Ollama API.
5. Llama 3.2 generates a response.
6. The backend saves the user message and AI response.
7. The response is returned to the frontend.
8. JavaScript displays the answer in the chat interface.

**Important:** The AI model was integrated into the application; it was not trained from scratch.

### Phase 6: Testing and Deployment

After development, the application was tested locally using the Flask development server.

The application was then uploaded to GitHub for source code management.

For online hosting, Render was configured as a Python Web Service with Gunicorn as the application server.

---

## 🔄 Application Workflow

Here is how a student uses CareerPilot AI:

```text
        OPEN WEBSITE
             |
             v
        HOME PAGE
             |
             v
    REGISTER / LOGIN
             |
             v
       DASHBOARD
             |
       +-----+------+
       |            |
       v            v
   MY PROFILE   AI ASSISTANT
       |            |
       v            v
 UPDATE DETAILS  ASK QUESTION
                    |
                    v
              FLASK BACKEND
                    |
                    v
                OLLAMA
                    |
                    v
               LLAMA 3.2
                    |
                    v
             AI RESPONSE
                    |
                    v
             SAVE HISTORY
                    |
                    v
             DISPLAY ANSWER
```

---

## 🗂️ Project Structure

```text
CareerPilot-MINI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── profile.html
│   │   ├── assistant.html
│   │   └── careers.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       ├── js/
│       │   └── chat.js
│       └── images/
│
└── instance/
    └── careerpilot.db
```

---

## ⚙️ Installation & Setup

Follow these steps to run CareerPilot AI on your local machine.

### Prerequisites

- Python 3.x
- Git
- pip
- Ollama

### Step 1: Clone the Repository

```bash
git clone https://github.com/Codectrix-0/CareerPilot-AI.git
```

### Step 2: Navigate to the Project

```bash
cd CareerPilot-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

For Windows:

```powershell
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Set Up Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.2
```

Ensure the Ollama service is running locally.

### Step 7: Start the Flask Application

```bash
python app.py
```

### Step 8: Open in Browser

```text
http://127.0.0.1:5000
```

The application should now be accessible on your local machine.

---

## 🌐 Live Application

**Live Website:**  
https://careerpilot-ai-b88h.onrender.com

**GitHub Repository:**  
https://github.com/Codectrix-0/CareerPilot-AI

The application is deployed using Render. The free hosting instance may take additional time to respond after a period of inactivity.

**Deployment Note:** The hosted web application does not automatically have access to Ollama running on a developer's local computer. Online AI functionality requires a separately hosted or configured AI service. The SQLite database also requires suitable persistent storage for production use.

---

## 🔐 Security and Data Management

- Passwords are stored as hashes rather than plain text.
- Flask-Login manages authenticated user sessions.
- Protected routes restrict access to authenticated users.
- Chat messages are associated with their respective student IDs.
- Sensitive environment files and local development data should not be committed to the public repository.

---

## 🚀 Future Scope

CareerPilot AI can be enhanced further with:

- Personalized AI career recommendations.
- Aptitude and interest assessment tests.
- Detailed career roadmaps.
- Mentor interaction and support.
- Scholarship discovery.
- Learning resource recommendations.
- Student progress tracking.
- More advanced career analytics.

---

## 💡 Why CareerPilot AI?

Career decisions can shape a student's future, but finding the right direction is not always easy.

CareerPilot AI aims to make career exploration more approachable by bringing student profiles, career discovery, and AI-powered guidance together in one platform.

**Explore your interests. Discover new opportunities. Build your future with confidence.**

---

<p align="center">
  **CAREERPILOT AI**
  <br/>
  *Discover Your Path. Design Your Future.*
</p>
