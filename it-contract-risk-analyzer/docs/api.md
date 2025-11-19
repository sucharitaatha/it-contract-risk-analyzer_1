# API Documentation for IT Contract Risk Analyzer

## Overview
The IT Contract Risk Analyzer provides a set of API endpoints for analyzing IT service-based contracts for risk assessment. The application utilizes a large language model (LLM) to extract relevant information from contracts and assess risk based on predefined risk clauses.

## Base URL
The base URL for the API is:
```
http://localhost:8000/api/v1
```

## Endpoints

### 1. Upload Contract
- **POST** `/contracts/upload`
- **Description**: Upload a contract PDF for analysis.
- **Request Body**: 
  - `file`: The contract PDF file to be uploaded.
- **Response**:
  - `200 OK`: Returns a JSON object with the analysis results.
  - `400 Bad Request`: If the file is not a valid PDF.

### 2. Get Risk Assessment
- **GET** `/contracts/risk-assessment/{contract_id}`
- **Description**: Retrieve the risk assessment for a previously uploaded contract.
- **Path Parameters**:
  - `contract_id`: The ID of the contract for which to retrieve the risk assessment.
- **Response**:
  - `200 OK`: Returns a JSON object with the risk assessment details.
  - `404 Not Found`: If the contract ID does not exist.

### 3. Chatbot Inquiry
- **POST** `/chatbot/inquire`
- **Description**: Send an inquiry to the chatbot regarding contract details.
- **Request Body**:
  - `question`: The question to ask the chatbot.
- **Response**:
  - `200 OK`: Returns a JSON object with the chatbot's response.
  - `400 Bad Request`: If the question is not provided.

## Error Handling
All endpoints return standardized error responses in the following format:
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Error message describing the issue."
  }
}
```

## Authentication
Currently, the API does not require authentication. Future versions may implement API key or token-based authentication.

## Rate Limiting
The API may implement rate limiting in future versions to prevent abuse and ensure fair usage.

## Contact
For any questions or support, please contact the development team at support@itcontractanalyzer.com.