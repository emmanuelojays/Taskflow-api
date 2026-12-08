# TaskFlow API 🚀

TaskFlow is a task management REST API designed to help users create, organize, update, and manage their daily tasks.

This is my first backend engineering project, built as part of my journey towards becoming a Backend, DevOps, and Cloud Engineer.

The goal is to understand how backend applications work, from development and database management to containerization and cloud deployment.

## 📌 Project Status

🚧 Currently in development.

## 🛠️ Technologies

The planned technology stack for this project includes:

- Python — Backend programming language
- FastAPI — REST API development
- SQLite — Database management
- Swagger UI — Interactive API documentation
- Postman — API testing
- Git — Version control
- GitHub — Source code management
- Docker — Containerization
- GitHub Actions — CI/CD automation

  ## ✨ Features

Planned features include:

- Create new tasks
- Retrieve all tasks
- Retrieve individual tasks
- Update existing tasks
- Delete tasks
- Mark tasks as completed
- Persistent database storage
- Input validation and error handling
- Interactive API documentation
- Application health monitoring

Users will be able to:

- Create tasks with titles and descriptions.
- View and organize their daily tasks.
- Update task information.
- Track completed and pending tasks.
- Delete tasks they no longer need.
- Interact with the API using Swagger UI or Postman.

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Welcome message |
| GET | /tasks | Retrieve all tasks |
| GET | /tasks/{id} | Retrieve a specific task |
| POST | /tasks | Create a new task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |
| GET | /health | Check API health |

These endpoints are planned for the initial release.

## ⌨️ Keyboard Shortcuts

TaskFlow is a backend API and does not currently have custom keyboard shortcuts.

However, the following shortcuts are useful during development:

| Shortcut | Action |
|----------|--------|
| Ctrl + C | Stop the development server |
| Ctrl + S | Save changes in the code editor |
| Ctrl + F | Search within a page |
| Ctrl + ` | Toggle the terminal in VS Code |
| Ctrl + Shift + P | Open the VS Code command palette |

## 🧠 The Process

I started this project with the intention of understanding how real-world backend applications are developed.

Rather than focusing only on making the application work, I want to understand the logic behind every feature, the importance of writing maintainable code, and how applications move from a local development environment to the cloud.

My development approach is to start small, understand the fundamentals, and gradually introduce more advanced engineering concepts.

## ⚙️ How I'm Building It

- [ ] Set up the development environment.
- [ ] Create the project structure.
- [ ] Configure FastAPI.
- [ ] Develop REST API endpoints.
- [ ] Implement CRUD operations.
- [ ] Integrate an SQLite database.
- [ ] Implement data validation.
- [ ] Test API endpoints.
- [ ] Write automated tests.
- [ ] Containerize the application using Docker.
- [ ] Configure a CI/CD pipeline.
- [ ] Deploy the application to the cloud.

## 📚 What I'm Learning

Through this project, I aim to develop a practical understanding of:

- Backend application architecture
- REST API principles
- HTTP methods and status codes
- CRUD operations
- Database management
- Error handling and debugging
- Writing clean and maintainable code
- Git and GitHub workflows
- Containerization
- Continuous integration and deployment
- Cloud infrastructure fundamentals

This section will be updated as I gain hands-on experience throughout the project.

## 🔮 How It Can Be Improved

Future improvements include:

- User registration and authentication
- JWT-based authentication
- PostgreSQL database integration
- Task priorities and deadlines
- Search and filtering functionality
- Pagination
- Redis caching
- Automated testing
- Application logging and monitoring
- A frontend dashboard
- Cloud deployment
- Infrastructure as Code
- Kubernetes orchestration

## 🚀 How to Run the Project

The following setup instructions are planned for the initial release and will be verified once the application is implemented.

### 1. Clone the repository

```bash
git clone https://github.com/emmanuelojays/taskflow-api.git
```

### 2. Navigate into the project directory

```bash
cd taskflow-api
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the development server

```bash
uvicorn main:app --reload
```

### 7. Access the application


## 🎥 Live Demo

A video demonstration will be added once the first working version of the application is complete.

Developed by [Emmanuel](https://github.com/emmanuelojays)

*Learning by building, growing through challenges, and improving one commit at a time.*
