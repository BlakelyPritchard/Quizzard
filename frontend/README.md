# Quizzard Frontend

Modern React frontend for the IBM Sales Quiz Platform.

## 🚀 Quick Start

### Prerequisites

You need Node.js installed. If you don't have it:

**Option 1: Using Homebrew (recommended for macOS)**
```bash
brew install node
```

**Option 2: Download from nodejs.org**
Visit https://nodejs.org/ and download the LTS version

**Option 3: Using nvm**
```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install --lts
```

### Installation

```bash
# Navigate to frontend directory
cd /Users/blakelypritchard/Desktop/Quizzard/frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The app will be available at **http://localhost:5173**

## 📁 Project Structure

```
frontend/
├── src/
│   ├── pages/           # Page components
│   │   ├── Login.jsx
│   │   ├── Register.jsx
│   │   ├── Dashboard.jsx
│   │   ├── Quiz.jsx
│   │   ├── Results.jsx
│   │   ├── Leaderboard.jsx
│   │   └── Profile.jsx
│   ├── hooks/           # Custom React hooks
│   │   └── useAuth.js
│   ├── utils/           # Utility functions
│   │   └── api.js
│   ├── App.jsx          # Main app with routing
│   ├── main.jsx         # Entry point
│   └── index.css        # Global styles
├── index.html
├── package.json
├── vite.config.js
└── tailwind.config.js
```

## 🎨 Features

### Authentication
- ✅ User registration with email and password
- ✅ Login with JWT tokens
- ✅ Protected routes
- ✅ Automatic token refresh

### Quiz System
- ✅ Daily quiz
- ✅ Custom quiz builder with category selection
- ✅ Difficulty level filtering
- ✅ Real-time scoring
- ✅ Instant feedback with explanations
- ✅ Progress tracking

### Gamification
- ✅ Points system
- ✅ Streak tracking
- ✅ Badge collection
- ✅ Leaderboard (global and team)

### User Experience
- ✅ Responsive design (mobile, tablet, desktop)
- ✅ Modern UI with Tailwind CSS
- ✅ Smooth animations
- ✅ Loading states
- ✅ Error handling

## 🎯 Available Categories

1. **AI & Data** 🤖
   - Watson products
   - Data analytics
   - Machine learning

2. **Cloud & Infrastructure** ☁️
   - IBM Cloud
   - Red Hat OpenShift
   - Hybrid cloud solutions

3. **Security** 🔒
   - QRadar
   - Guardium
   - Security solutions

4. **Sales Skills** 💼
   - Discovery techniques
   - Value propositions
   - Objection handling

5. **Automation & AIOps** ⚙️
   - IBM Maximo
   - IBM Instana
   - IBM Turbonomic
   - IBM Envizi
   - IBM Verify

## 🛠️ Tech Stack

- **React 18** - UI library
- **React Router** - Navigation
- **Axios** - HTTP client
- **Tailwind CSS** - Styling
- **Vite** - Build tool

## 📝 Scripts

```bash
# Development
npm run dev          # Start dev server

# Production
npm run build        # Build for production
npm run preview      # Preview production build

# Linting
npm run lint         # Run ESLint
```

## 🔧 Configuration

### API Endpoint

The frontend is configured to connect to the backend at `http://localhost:8000`. This is set in:
- `src/utils/api.js` - API base URL
- `vite.config.js` - Proxy configuration

### Environment Variables

Create a `.env` file if you need to customize:

```env
VITE_API_URL=http://localhost:8000
```

## 🎨 Customization

### Colors

Edit `tailwind.config.js` to change the primary color scheme:

```javascript
theme: {
  extend: {
    colors: {
      primary: {
        // Your custom colors
      }
    }
  }
}
```

### Styling

Global styles are in `src/index.css`. Component-specific styles use Tailwind utility classes.

## 🐛 Troubleshooting

### Port Already in Use

If port 5173 is already in use:

```bash
# Kill the process using the port
lsof -ti:5173 | xargs kill -9

# Or use a different port
npm run dev -- --port 3000
```

### API Connection Issues

1. Make sure the backend is running at `http://localhost:8000`
2. Check CORS settings in backend
3. Verify network requests in browser DevTools

### Build Errors

```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

## 📱 Responsive Design

The app is fully responsive and works on:
- 📱 Mobile (320px+)
- 📱 Tablet (768px+)
- 💻 Desktop (1024px+)
- 🖥️ Large screens (1280px+)

## 🚀 Deployment

### Build for Production

```bash
npm run build
```

This creates an optimized build in the `dist/` folder.

### Deploy Options

1. **Vercel** (recommended)
   ```bash
   npm install -g vercel
   vercel
   ```

2. **Netlify**
   - Connect your GitHub repo
   - Build command: `npm run build`
   - Publish directory: `dist`

3. **Static Hosting**
   - Upload `dist/` folder to any static host
   - Configure redirects for SPA routing

## 📚 Learn More

- [React Documentation](https://react.dev)
- [Vite Documentation](https://vitejs.dev)
- [Tailwind CSS](https://tailwindcss.com)
- [React Router](https://reactrouter.com)

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## 📄 License

MIT License - feel free to use this project for learning and development!