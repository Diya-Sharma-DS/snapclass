# SnapClass: AI-Powered Attendance System

![Home screen](screenshots/home.png)

## Table of Contents

- [Introduction](#introduction)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Installation and Setup](#installation-and-setup)
- [Usage](#usage)
- [Technologies Used](#technologies-used)
- [Acknowledgments](#acknowledgments)
- [Demo](#demo)

## Introduction

SnapClass is a web app that automates classroom attendance using computer vision and facial recognition. Instead of calling out a roll, a teacher uploads a single class photo and SnapClass detects every face, matches each one against enrolled students and marks attendance instantly.

The app is built with Python and Streamlit, uses `face_recognition` (dlib) for the recognition itself and stores accounts and records in Supabase. It has two portals, one for teachers and one for students, both reachable from the home screen.

## Features

- **Photo-based group attendance:** Upload one class photo and every recognised student is marked present automatically.
- **Face recognition:** Face encodings are generated with `face_recognition` and compared against each enrolled student.
- **Voice recognition:** Speaker embeddings from `resemblyzer` and `librosa` add a second way to verify a student.
- **Two portals:** Separate Teacher and Student screens, chosen from the home page.
- **QR-code enrollment:** Teachers generate a QR code and join link for a class, and students are enrolled by opening it (`?join-code=...`).
- **Secure accounts:** Passwords are hashed with `bcrypt`.
- **Attendance records:** Results are saved to Supabase and shown as tables.

## System Architecture

The app is a Streamlit multi-screen application. `app.py` is the entry point and decides which screen to show based on the login type stored in the session.

**Core components**

- `app.py`: Sets the page config, tracks `login_type` in session state and routes to the home, teacher or student screen. It also handles the `join-code` query parameter and opens the auto-enroll dialog for logged-in students.
- `src/screens/home_screen.py`: Landing page with the Student Portal and Teacher Portal buttons.
- `src/screens/teacher_screen.py`: Teacher dashboard for classes, QR codes and uploading class photos.
- `src/screens/student_screen.py`: Student dashboard for registration, face and voice enrollment and viewing attendance.
- `src/components/dialog_auto_enroll.py`: Dialog that enrolls a student into a class from a join code.

**Screen routing**

| `login_type` | Screen shown |
|---|---|
| `None` | Home screen |
| `teacher` | Teacher screen |
| `student` | Student screen |

**Attendance flow**

1. The teacher uploads a class photo.
2. Faces are detected and converted to encodings with dlib.
3. Each encoding is compared with the stored encodings of students enrolled in the class.
4. Matches are marked present and the attendance record is saved to Supabase.

**Project structure**

```
snapclass/
├── app.py
├── requirements.txt
├── assets/
└── src/
    ├── screens/
    │   ├── home_screen.py
    │   ├── teacher_screen.py
    │   └── student_screen.py
    └── components/
        └── dialog_auto_enroll.py
```

## Installation and Setup

### Prerequisites

- Python 3.10 or newer
- Git
- A Supabase project

### Build and run

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

2. Create and activate a virtual environment:

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

`dlib-bin` provides a prebuilt dlib so you don't need to compile it, and `setuptools<70.0.0` is pinned for compatibility with `face_recognition_models`.

4. Add your Supabase credentials. Create `.streamlit/secrets.toml` (keep it out of Git):

```toml
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-supabase-key"
```

5. Create the tables the app needs in Supabase (for example teachers, students, classes and attendance).

6. Start the app:

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

**Important:** The favicon is loaded from a relative path, so run the command from the project root.

## Usage

### For teachers

1. Click **Teacher Portal** on the home screen and sign up or log in.
2. Create a class and share its QR code or join link with students.
3. Upload a group photo of the class.
4. Review the attendance that SnapClass marks.

### For students

1. Click **Student Portal** on the home screen, or open the join link your teacher shared.
2. Create an account and register your face (and voice).
3. Once enrolled, you are marked present automatically whenever you appear in a class photo.
4. View your attendance from your dashboard.

### Notes

- Use clear, well-lit photos where faces are visible for the best results.
- Face and voice data are biometric. Get consent from students and follow local privacy rules.

## Technologies Used

- **Language:** Python 3.10+
- **Frontend:** Streamlit
- **Face recognition:** `face_recognition`, dlib (`dlib-bin`), OpenCV
- **Voice recognition:** `librosa`, `resemblyzer`
- **Database:** Supabase
- **Authentication:** bcrypt
- **Utilities:** numpy, pandas, scikit-learn, Pillow, segno (QR codes)
- **Version control:** Git and GitHub

## Acknowledgments

Developed by <your name / team>.

Credits

- [face_recognition](https://github.com/ageitgey/face_recognition) by Adam Geitgey
- [dlib](http://dlib.net/)
- [Resemblyzer](https://github.com/resemble-ai/Resemblyzer)
- [Streamlit](https://streamlit.io/)
- [Supabase](https://supabase.com/)

## Demo

Home screen

![Home screen](screenshots/home.png)

Teacher portal

![Teacher portal](screenshots/teacher.png)

Student portal

![Student portal](screenshots/student.png)
