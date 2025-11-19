#!/bin/bash

# This script deploys the IT Contract Risk Analyzer application.

# Build the Docker images
docker-compose build

# Run the application in detached mode
docker-compose up -d

# Wait for the services to start
echo "Waiting for services to start..."
sleep 10

# Run database migrations if applicable
# Uncomment the following line if using a migration tool
# docker-compose exec backend alembic upgrade head

echo "Deployment completed. The application is running."