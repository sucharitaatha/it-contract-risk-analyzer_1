# IT Contract Risk Analyzer

## Overview
The IT Contract Risk Analyzer is a comprehensive application designed to analyze IT service-based contracts for risk assessment. It leverages a large language model (LLM) to evaluate contracts against predefined risk clauses, providing users with a risk score and insights into potential liabilities. The application features a user-friendly interface for risk scoring and includes a chatbot for contract inquiries.

## Features
- **Contract Analysis**: Upload contracts in PDF format for automated analysis.
- **Risk Scoring**: Receive a risk score based on the analysis of predefined risk clauses.
- **Chatbot Functionality**: Interact with a chatbot to inquire about specific contract details and receive instant responses.
- **User Interface**: A responsive frontend built with React, providing an intuitive user experience.

## Project Structure
```
it-contract-risk-analyzer
├── backend                # Backend application
│   ├── app                # Main application code
│   ├── Dockerfile         # Docker configuration for backend
│   └── tests              # Unit tests for backend
├── frontend               # Frontend application
│   ├── public             # Public assets
│   └── src                # Source code for frontend
├── model-prompts          # Prompts and templates for LLM
├── infra                  # Infrastructure configuration
├── scripts                # Scripts for development and deployment
├── tests                  # End-to-end and integration tests
├── docs                   # Documentation
├── .gitignore             # Git ignore file
├── LICENSE                # License information
└── README.md              # Project overview and documentation
```

## Installation
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/it-contract-risk-analyzer.git
   cd it-contract-risk-analyzer
   ```

2. Set up the backend:
   - Navigate to the `backend` directory and install dependencies:
     ```
     cd backend/app
     pip install -r requirements.txt
     ```

3. Set up the frontend:
   - Navigate to the `frontend` directory and install dependencies:
     ```
     cd frontend
     npm install
     ```

4. Run the application:
   - Start the backend server:
     ```
     cd backend
     uvicorn app.main:app --reload
     ```
   - Start the frontend development server:
     ```
     cd frontend
     npm run dev
     ```

## Usage
- Access the frontend application at `http://localhost:3000`.
- Use the contract analysis feature to upload contracts and view risk assessments.
- Interact with the chatbot for inquiries related to contract details.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.