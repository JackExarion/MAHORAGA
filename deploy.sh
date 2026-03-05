#!/bin/bash

# MAHORAGA Deployment Script
# This script sets up the entire system locally

set -e

echo "🚀 Starting MAHORAGA Deployment..."
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created. Please update SECRET_KEY and other values if needed."
fi

# Create necessary directories
mkdir -p backend/uploads
mkdir -p frontend/src/pages
mkdir -p frontend/src/components

echo "📦 Building Docker images..."
docker-compose build

echo "🚀 Starting services..."
docker-compose up -d

echo ""
echo "✅ Deployment complete!"
echo ""
echo "📊 Services running on:"
echo "   Frontend:      http://localhost:3000"
echo "   Backend API:   http://localhost:8000"
echo "   Auth Service:  http://localhost:8003"
echo "   Optimizer:     http://localhost:8001"
echo "   Meta-Learning: http://localhost:8002"
echo "   Database:      localhost:5432"
echo ""
echo "📚 Documentation: Check README.md for API endpoints"
echo ""
echo "To view logs:"
echo "   docker-compose logs -f"
echo ""
echo "To stop services:"
echo "   docker-compose down"
