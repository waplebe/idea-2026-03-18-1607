# Simple Task Manager API & Web App

**Description:**

This project provides a simple task management API and a corresponding web application. It allows users to create, read, update, and delete tasks. The backend is built using FastAPI, providing a fast and modern API. The frontend is a basic HTML/CSS/JavaScript application for interacting with the API.

**Why it's useful:**

This project demonstrates a full-stack web application using a popular Python framework (FastAPI) and a simple frontend. It's a good starting point for learning web development, API design, and database interaction.  It's a practical example of a task management system, which is a common need for individuals and teams.

**Installation & Setup:**

1.  **Clone the repository:**
    ```bash
    git clone https://github/your-username/simple-task-manager.git
    cd simple-task-manager
    ```

2.  **Set up the environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # Linux/macOS
    # venv\Scripts\activate  # Windows
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a `.env.example` file in the root directory and populate it with the following (replace with your actual values):

    ```
    DATABASE_URL=sqlite:///tasks.db
    ```

5.  **Run the backend:**
    ```bash
    uvicorn app:app --reload
    ```

6.  **Run the frontend:**
    ```bash
    python frontend/index.js
    ```

    Open your web browser and navigate to `http://localhost:5000`.

**API Endpoints:**

*   `GET /tasks`: Retrieves all tasks.
*   `POST /tasks`: Creates a new task.  Request body: `{ "title": "Task Title", "description": "Task Description" }`
*   `GET /tasks/{id}`: Retrieves a specific task by ID.
*   `PUT /tasks/{id}`: Updates a specific task by ID. Request body: `{ "title": "New Title", "description": "New Description" }`
*   `DELETE /tasks/{id}`: Deletes a specific task by ID.

**Examples:**

*   **Create a task:**
    `POST /tasks` with body: `{"title": "Grocery Shopping", "description": "Buy milk, eggs, and bread"}`
*   **Get all tasks:**
    `GET /tasks`
*   **Update a task:**
    `PUT /tasks/1` with body: `{"title": "Grocery Shopping", "description": "Buy milk, eggs, and bread - organic"}`

**License:**

MIT License