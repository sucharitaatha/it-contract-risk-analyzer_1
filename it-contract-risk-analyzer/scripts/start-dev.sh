#!/bin/bash

# Start the backend server
cd backend/app
uvicorn main:app --host 0.0.0.0 --port 8000 --reload &

# Start the frontend development server
cd ../../frontend
npm install
npm run dev &

# Wait for both servers to start
wait