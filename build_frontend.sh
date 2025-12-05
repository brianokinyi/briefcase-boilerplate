#!/bin/bash
# Build script for Vue.js frontend

echo "Building Vue.js frontend..."
cd frontend
npm install
npm run build
echo "Frontend build complete! Output is in app/backend/ui/dist/"

