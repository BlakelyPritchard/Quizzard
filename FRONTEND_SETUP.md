# Frontend Setup Guide

## Prerequisites

You need to install Node.js first. Here are the installation options:

### Option 1: Install Homebrew (if not installed) then Node.js
```bash
# Install Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Node.js
brew install node
```

### Option 2: Download Node.js directly
Visit https://nodejs.org/ and download the macOS installer (LTS version recommended)

### Option 3: Use nvm (Node Version Manager)
```bash
# Install nvm
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash

# Install Node.js
nvm install --lts
nvm use --lts
```

## Verify Installation
```bash
node --version
npm --version
```

## Setup Frontend

Once Node.js is installed, run these commands:

```bash
cd /Users/blakelypritchard/Desktop/Quizzard/frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at http://localhost:5173

## What's Included

- ✅ React 18 with Vite
- ✅ React Router for navigation
- ✅ Axios for API calls
- ✅ Modern UI with Tailwind CSS
- ✅ Authentication flow
- ✅ Quiz interface
- ✅ Leaderboard
- ✅ User profile
- ✅ Category selection

## Project Structure

```
frontend/
├── src/
│   ├── components/     # Reusable UI components
│   ├── pages/          # Page components
│   ├── hooks/          # Custom React hooks
│   ├── utils/          # Utility functions
│   ├── styles/         # CSS files
│   ├── App.jsx         # Main app component
│   └── main.jsx        # Entry point
├── public/             # Static assets
├── index.html          # HTML template
├── package.json        # Dependencies
└── vite.config.js      # Vite configuration