# Task Management REST API

A RESTful backend API built using Flask and SQLite to manage tasks.

## Features
- Create a task
- Get all tasks
- Get task by ID
- Delete a task
- Mark task as completed

## Tech Stack
- Python
- Flask
- SQLite
- REST APIs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------------------|---------------------------------|
| POST   | /tasks               | Create a new task               |
| GET    | /tasks               | Get all tasks                   |
| GET    | /tasks/<id>          | Get task by ID                  |
| DELETE | /tasks/<id>          | Delete a task                   |
| PATCH  | /tasks/<id>/complete | Mark task as completed          |

## Notes
- Uses layered architecture (routes, business logic, database)
- Input validation and proper HTTP status codes
- API tested using Thunder Client / Postman