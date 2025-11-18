# ✅ Getting Started Checklist

## Part 1: Review Documentation (5 minutes)

- [ ] Read `.github/copilot-instructions.md` - AI agent guidelines
- [ ] Skim `DASHBOARD_QUICKSTART.md` - Overview of what was built
- [ ] Review `DASHBOARD_VISUAL_GUIDE.md` - What the UI looks like
- [ ] Check `COMPLETION_SUMMARY.md` - Detailed summary of deliverables

## Part 2: Setup Dashboard (5 minutes)

```powershell
# Navigate to dashboard directory
cd c:\Users\YASWANTH\OneDrive\epics\dashboard

# Install Node dependencies
npm install

# Start development server
npm run dev
```

- [ ] npm install completes successfully
- [ ] Dev server starts without errors
- [ ] Browser opens automatically to http://localhost:5173
- [ ] Dashboard loads and displays properly

## Part 3: Explore Dashboard (5 minutes)

### Dashboard Tab
- [ ] See 4 KPI metric cards displaying
- [ ] View 3 risk threshold gradient cards
- [ ] Read system overview information
- [ ] Check responsiveness by resizing browser

### Analytics Tab
- [ ] View feature importance chart with 8 bars
- [ ] See performance stats (Accuracy 99.5%, MAPE 0.5%)
- [ ] Read 4 insight cards

### Predict Tab - Manual Mode
- [ ] See form with 6 input fields
- [ ] Click "Generate Prediction" button
- [ ] View risk box result (randomly generated for demo)
- [ ] Change input values and generate another prediction

### Predict Tab - Real-Time Mode
- [ ] See weather info section
- [ ] Click "Get Real-Time Prediction" button
- [ ] View result
- [ ] Note: Currently shows placeholder (ready for Open-Meteo integration)

### Predict Tab - Batch Mode
- [ ] See file upload area
- [ ] Try uploading a CSV file
- [ ] Click "Predict Batch" button
- [ ] View batch prediction result

### Mobile Responsiveness
- [ ] Resize browser to tablet size (768px)
- [ ] Verify layouts adjust to single column
- [ ] Check fonts remain readable
- [ ] Test touch-friendly button sizes
- [ ] Resize to mobile (480px) and verify mobile layout

## Part 4: Test Interactive Features (3 minutes)

- [ ] Click tab buttons (Dashboard → Analytics → Predict)
- [ ] Hover over metric cards (should lift effect)
- [ ] Hover over gradient cards (should lift with shadow)
- [ ] Toggle prediction modes (buttons highlight properly)
- [ ] Observe animations (page transitions, loader, bars)

## Part 5: Inspect Code (5 minutes)

### Open DevTools (F12)
- [ ] Check CSS in DevTools
- [ ] Verify CSS variables are loaded
- [ ] Inspect component structure

### Key Files to Review
- [ ] `src/App.tsx` - Main app structure
- [ ] `src/components/Dashboard.tsx` - Dashboard page example
- [ ] `src/components/PredictionPanel.tsx` - Form handling example
- [ ] `src/index.css` - CSS variables and global styles

## Part 6: Verify Project Structure

```
✓ Confirm these files exist:
  - dashboard/package.json
  - dashboard/src/main.tsx
  - dashboard/src/App.tsx
  - dashboard/src/index.css
  - dashboard/src/components/Header.tsx
  - dashboard/src/components/Dashboard.tsx
  - dashboard/src/components/Analytics.tsx
  - dashboard/src/components/PredictionPanel.tsx
  - dashboard/vite.config.ts
  - dashboard/tsconfig.json
  - dashboard/index.html
  - dashboard/README.md
  - .github/copilot-instructions.md
```

## Part 7: Optional Enhancements (Next Steps)

### Easy Wins
- [ ] Change primary color in `src/index.css` (--primary variable)
- [ ] Add new KPI card to Dashboard
- [ ] Modify risk thresholds in Analytics
- [ ] Add new prediction mode

### Integration Tasks
- [ ] Replace mock data with API calls to FastAPI backend
- [ ] Implement real Open-Meteo weather API integration
- [ ] Connect feature importance to backend endpoint
- [ ] Add real CSV batch processing

### Advanced Features
- [ ] Add time-series chart with Plotly
- [ ] Implement dark mode toggle
- [ ] Add date range filtering
- [ ] Create export to CSV/PDF functionality
- [ ] Add real-time WebSocket updates

## Part 8: Production Build (2 minutes)

```powershell
# Build for production
npm run build

# Output will be in dashboard/dist/
# This folder is ready to deploy
```

- [ ] Build completes without errors
- [ ] Check dist/ folder is created
- [ ] Verify dist/index.html exists
- [ ] Estimated size ~80KB gzipped

## Part 9: Deployment Options (Choose One)

### Option A: Vercel (Simplest)
```powershell
npm install -g vercel
vercel
# Follow prompts, select dashboard/ as project root
```
- [ ] Vercel CLI installed
- [ ] Project deployed successfully
- [ ] Visit deployed URL

### Option B: Netlify
```powershell
npm run build
# Drag dist/ folder to Netlify dashboard
```
- [ ] Production build created
- [ ] Folder dropped on Netlify
- [ ] Visit deployed URL

### Option C: GitHub Pages
```powershell
npm run build
# Push dist/ to gh-pages branch
```
- [ ] Build created
- [ ] Pushed to GitHub
- [ ] Visit https://username.github.io/epics

### Option D: Self-Hosted
```powershell
npm run build
# Serve dist/ folder with nginx/Apache
```
- [ ] Build created
- [ ] Server configured
- [ ] Public URL accessible

## Part 10: Backend Integration Preparation

### What You'll Need
- [ ] FastAPI backend running on http://localhost:8000
- [ ] API endpoints:
  - `POST /api/predict/manual`
  - `GET /api/predict/weather`
  - `POST /api/predict/batch`
  - `GET /api/analytics/features`

### Integration Steps
1. [ ] Replace mock data functions in `PredictionPanel.tsx`
2. [ ] Update API base URL in environment variables
3. [ ] Connect real weather API in Real-Time mode
4. [ ] Test predictions with actual model

## Part 11: Documentation Review

- [ ] `.github/copilot-instructions.md` - Understand project architecture
- [ ] `dashboard/README.md` - Technical dashboard documentation
- [ ] `DASHBOARD_QUICKSTART.md` - Quick reference
- [ ] `DASHBOARD_VISUAL_GUIDE.md` - UI/UX details
- [ ] `COMPLETION_SUMMARY.md` - What was created

## Part 12: Troubleshooting

If you encounter issues:

| Issue | Solution |
|-------|----------|
| `npm install` fails | Delete `node_modules` and `package-lock.json`, retry |
| Port 5173 in use | Run `npm run dev -- --port 3000` |
| Browser doesn't open | Manually visit `http://localhost:5173` |
| Styles not loading | Clear browser cache (Ctrl+Shift+Delete) |
| TypeScript errors | Run `npm run build` to check for issues |
| Components not rendering | Check browser console for errors (F12) |

## Part 13: Ask for Help

If stuck, check:
- [ ] Browser console (F12) for JavaScript errors
- [ ] Network tab (F12) for failed requests
- [ ] Terminal output for server errors
- [ ] Documentation files for examples
- [ ] Component TypeScript definitions for prop types

## Summary Checklist

### ✅ Complete When You Can:
- [ ] Dashboard loads and displays
- [ ] All 3 tabs work and show content
- [ ] Prediction modes toggle properly
- [ ] Mobile responsive design works
- [ ] You understand component structure
- [ ] You can explain the data flow
- [ ] You know how to modify colors/styling
- [ ] You know where to add new features
- [ ] You're ready to integrate backend
- [ ] You understand the AI instructions guide

---

## Quick Command Reference

```powershell
# Start development
cd dashboard && npm install && npm run dev

# Build for production
cd dashboard && npm run build

# Check TypeScript
cd dashboard && npm run build

# Kill dev server
# Press Ctrl+C in terminal

# Run on different port
npm run dev -- --port 3000

# Clean reinstall
rm -r node_modules package-lock.json
npm install
```

---

## What Each File Does

| File | Purpose | When to Edit |
|------|---------|--------------|
| `package.json` | Dependencies & scripts | Add new libraries |
| `vite.config.ts` | Build configuration | Change port, output path |
| `tsconfig.json` | TypeScript settings | Strict mode, module resolution |
| `src/main.tsx` | React entry point | Almost never |
| `src/index.css` | Global styles & variables | Customize colors/fonts |
| `src/App.tsx` | Main layout & navigation | Add/remove pages |
| `src/components/*.tsx` | React components | Modify content & features |
| `README.md` | Documentation | Update as you add features |

---

## Expected Screen Sizes to Test

- [ ] Desktop: 1920x1080 (full layout)
- [ ] Laptop: 1366x768 (full layout)
- [ ] Tablet: 768x1024 (single column)
- [ ] Large Phone: 414x896 (single column)
- [ ] Small Phone: 375x667 (single column)

---

## Success Indicators

✅ You're successful when:
1. Dashboard loads at http://localhost:5173
2. All three tabs display without errors
3. Predictions can be generated in all modes
4. Mobile layout works on small screens
5. You can modify the code and see live updates
6. Production build creates dist/ folder
7. You understand the component structure
8. You could add a new metric card if asked
9. You know where the color definitions are
10. You understand what needs backend integration

---

## Next Session Checklist

For your next work session:
1. [ ] `npm run dev` to start dashboard
2. [ ] Check browser for errors (F12)
3. [ ] Review what you want to build
4. [ ] Edit relevant component files
5. [ ] Test changes in browser (auto-refresh)
6. [ ] Commit changes to git if using version control
7. [ ] Build for production when ready
8. [ ] Deploy to hosting platform

---

**You're all set! 🚀**

Start with `npm run dev` and explore the dashboard. Everything is set up and ready to go!

Questions? Check the documentation files first - they have answers! 📚
