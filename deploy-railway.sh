#!/bin/bash

# MAHORAGA Cloud Deployment Script (Railway Backend)
# This script sets up your backend on Railway for production

echo "🚀 MAHORAGA Cloud Deployment"
echo ""
echo "Prerequisites:"
echo "  1. Create Railway account: https://railway.app"
echo "  2. Install Railway CLI: npm install -g @railway/cli"
echo "  3. Login: railway login"
echo ""

# Initialize Railway
echo "📦 Initializing Railway..."
railway init

echo ""
echo "Adding PostgreSQL database..."
railway add

echo ""
echo "Setting up environment variables..."
echo "⚠️  YOU NEED TO:"
echo "  1. Go to Railway Dashboard"
echo "  2. Click your backend service"
echo "  3. Add these variables:"
echo ""
echo "     DATABASE_URL = (auto-filled from PostgreSQL service)"
echo "     SECRET_KEY = your-super-long-random-secret-key-12345"
echo "     FRONTEND_URL = https://your-frontend-url.vercel.app"
echo ""
echo "  4. Then run: railway up"
echo ""

echo "✅ Visit https://railway.app to manage your deployment"
