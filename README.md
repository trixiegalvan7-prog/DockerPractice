# Simple Docker Project

This is a simple example of a Python Flask application containerized with Docker.

## Project Structure

- `app.py`: The Python Flask application.
- `Dockerfile`: configuration to build the Docker image.
- `requirements.txt`: Python dependencies.

## Prerequisites

- Docker installed on your machine.
- Docker Desktop running (if on Windows/Mac).

## How to Build and Run used Docker

1.  **Build the Docker Image:**

    Open your terminal in this directory and run:

    ```bash
    docker build -t simple-flask-app .
    ```

2.  **Run the Container:**

    Run the following command to start the container mapping port 5000:

    ```bash
    docker run -p 5000:5000 simple-flask-app
    ```

3.  **Access the App:**

    Open your browser and navigate to `http://localhost:5000`. You should see the message "Hello from Docker!".

## How to Run Locally (without Docker)

1.  Install dependencies: `pip install -r requirements.txt`
2.  Run the app: `python app.py`
