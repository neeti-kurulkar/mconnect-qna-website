# College Q&A Platform

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.95%2B-teal)
![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-orange)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

A web-based Question-Answer platform designed for college students, enabling users to post questions, provide answers, and filter content by topics and relevance.  
Built with **FastAPI**, **MySQL**, and a responsive frontend using **HTML, CSS, and JavaScript**.

## Features

- **User Authentication** – Register and log in securely.
- **Post Questions** – Students can submit questions to the platform.
- **Answer Questions** – Other students can respond to posted questions.
- **Topic Filtering** – View questions by specific topics.
- **Relevance Filtering** – Sort and view content based on relevance.
- **Responsive UI** – Mobile-friendly interface with custom styles.
- **Persistent Storage** – MySQL database integration using SQLAlchemy ORM.

## Tech Stack

- **Backend:** FastAPI, SQLAlchemy
- **Frontend:** HTML5, CSS3, JavaScript
- **Database:** MySQL
- **Templating:** Jinja2
- **Other Tools:** Uvicorn, Starlette

## Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/your-username/college-qa-platform.git](https://github.com/your-username/college-qa-platform.git)
    cd college-qa-platform
    ```

2.  **Create and activate a virtual environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On macOS/Linux
    venv\Scripts\activate     # On Windows
    ```

3.  **Install dependencies**
    ```bash
    pip install -r requirement.txt
    ```

4.  **Configure the database connection**
    -   Create a new file named **`database.py`** in the root directory of the project.
    -   Add your MySQL database connection credentials to this file using the following structure:
        ```python
        # database.py
        from sqlalchemy import create_engine
        from sqlalchemy.ext.declarative import declarative_base
        from sqlalchemy.orm import sessionmaker

        SQLALCHEMY_DATABASE_URL = "mysql+mysqlconnector://<YOUR_USER>:<YOUR_PASSWORD>@<YOUR_HOST>/<YOUR_DB>"

        engine = create_engine(SQLALCHEMY_DATABASE_URL)
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        Base = declarative_base()
        ```
    -   **Replace** `<YOUR_USER>`, `<YOUR_PASSWORD>`, `<YOUR_HOST>`, and `<YOUR_DB>` with your actual MySQL credentials.

5.  **Run database migrations**
    -   This step will create the necessary tables in your database.
    ```bash
    python -c "from database import engine; import model; model.Base.metadata.create_all(bind=engine)"
    ```

6.  **Start the development server**
    ```bash
    uvicorn main:app --reload
    ```

7.  **Access the app**
    Open your browser and go to:
    `http://127.0.0.1:8000`

## Project Structure

```
Project1/
├── main.py               # FastAPI entry point
├── model.py              # Database models
├── schema.py             # Pydantic schemas
├── database.py           # Database connection
├── templates/            # HTML templates
├── static/               # CSS, JS, and images
├── requirement.txt       # Python dependencies
└── README.md             # Project documentation
```

## Usage

- **Register/Login** – Create an account or log in.
- **Post Questions** – Use the form to add new questions.
- **Answer Questions** – View and answer existing posts.
- **Filter by Topic/Relevance** – Use the filtering options to refine results.

## Screenshots

| Home Page | Post Question |
|-----------|---------------|
| ![Home](screenshots/homepage.png) | ![Post](screenshots/posts.png) |

| Answer Question | Topic Filter |
|-----------------|--------------|
| ![Answer](screenshots/responses.png) | ![Filter](screenshots/topics.png) |


## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
