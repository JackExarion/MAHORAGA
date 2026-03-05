#!/bin/bash

# MAHORAGA Cloud Deployment Script (Vercel Frontend)
# This script deploys your frontend to Vercel

echo "🎨 MAHORAGA Frontend Deployment to Vercel"
echo ""
echo "Prerequisites:"
echo "  1. Create Vercel account: https://vercel.com"
echo "  2. Install Vercel CLI: npm install -g vercel"
echo ""

cd frontend

echo "Logging into Vercel..."
vercel auth login

echo ""
echo "Deploying to Vercel..."
vercel deploy --prod

echo ""
echo "⚠️  When prompted, set environment variable:"
echo "  Key: REACT_APP_API_URL"
echo "  Value: https://your-railway-backend.railway.app"
echo ""

echo "✅ Your app is live! Check your dashboard at https://vercel.com"
