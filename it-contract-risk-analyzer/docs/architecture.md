# Architecture Overview of IT Contract Risk Analyzer

## Introduction
The IT Contract Risk Analyzer is a comprehensive application designed to analyze IT service-based contracts for risk assessment. It leverages a large language model (LLM) to evaluate contracts against predefined risk clauses, providing users with a risk score and insights into potential liabilities.

## System Architecture
The application is structured into two main components: the backend and the frontend.

### Backend
The backend is built using FastAPI and is responsible for processing contract uploads, analyzing risks, and serving API endpoints for the frontend. The key components include:

- **API Layer**: 
  - `main.py`: Entry point for the FastAPI application, initializing the app and including routes.
  - `routes.py`: Defines the main API routes, connecting endpoints to their respective handlers.
  - `contracts.py`: Handles contract uploads and processing, including risk analysis.
  - `chatbot.py`: Implements the chatbot functionality for contract inquiries.

- **Service Layer**: 
  - `llm_client.py`: Manages interactions with the large language model, sending requests and receiving responses.
  - `pdf_extractor.py`: Extracts text from PDF contracts for analysis.
  - `risk_engine.py`: Implements logic for analyzing contracts based on predefined risk clauses.
  - `scoring.py`: Calculates risk scores based on analysis results.

- **Model Layer**: 
  - `schemas.py`: Defines data models and schemas for API requests and responses.

- **Background Tasks**: 
  - `background_tasks.py`: Manages asynchronous processing of contracts.

- **Configuration**: 
  - `config.py`: Contains configuration settings such as API keys and environment variables.

### Frontend
The frontend is developed using React and provides a user-friendly interface for interacting with the application. Key components include:

- **Main Application**: 
  - `main.tsx`: Entry point for the React application.
  - `App.tsx`: Sets up routing and layout for the application.

- **Pages**: 
  - `Dashboard.tsx`: Displays overall risk scores and analytics.
  - `Analyzer.tsx`: Allows users to upload contracts and view risk assessments.
  - `Chatbot.tsx`: Enables interaction with the chatbot for contract inquiries.

- **Components**: 
  - `ContractUploader.tsx`: Component for uploading contract files.
  - `RiskScoreForm.tsx`: Displays and submits risk scores.
  - `ClauseList.tsx`: Displays a list of risk clauses.
  - `ChatWindow.tsx`: Interface for the chatbot.

- **Services**: 
  - `api.ts`: Contains functions for making API calls to the backend.

## Deployment
The application can be deployed using Docker, with configurations defined in `docker-compose.yml` and `Dockerfile`. Nginx is used as a reverse proxy to serve the application.

## Conclusion
The IT Contract Risk Analyzer provides a robust solution for analyzing IT service-based contracts, leveraging advanced language processing capabilities to assess risks effectively. The architecture is designed for scalability and ease of use, ensuring a seamless experience for users.