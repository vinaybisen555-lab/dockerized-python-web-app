# Dockerized Python Web App

A lightweight Python web application running inside a single Docker container.

## Features

- Single Docker container
- Environment-based configuration
- Lightweight Python application
- No external Python dependencies

## Requirements

- Docker installed and running

## Build and Run

Run the following two commands from the project directory.

### 1. Build the Docker image

docker build -t container-hello .

### 2. Run the Docker container

docker run --rm -p 8080:8080 -e APP_MESSAGE="Hello from Docker!" -e PORT=8080 container-hello

## Access the Application

Open http://localhost:8080 in your browser.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| APP_MESSAGE | Hello from Docker! | Message displayed in the browser |
| PORT | 8080 | Application listening port |

## Project Structure

- app.py - Python web application
- Dockerfile - Docker image configuration
- README.md - Project documentation

## Expected Output

Hello from Docker!