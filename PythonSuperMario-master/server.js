const express = require('express');
const multer  = require('multer');
const path    = require('path');
const fs      = require('fs');

const app  = express();
const PORT = 3000;

// ── CONFIG ─────────────────────────────────────────────────────────────
// Points directly to the 'screenshots' folder in the same directory as this file
const uploadsDir = path.join(__dirname, 'screenshots');

// Ensure the folder exists so it doesn't crash on startup
if (!fs.existsSync(uploadsDir)) {
    fs.mkdirSync(uploadsDir, { recursive: true });
}
// ───────────────────────────────────────────────────────────────────────

// Configure Multer to save incoming file uploads straight into the screenshots folder
const storage = multer.diskStorage({
    destination: (req, file, cb) => cb(null, uploadsDir),
    filename:    (req, file, cb) => {
        const ts = new Date().toISOString().replace(/[:.]/g, '-');
        cb(null, `capture-${ts}.png`);
    }
});
const upload = multer({ storage });

// ── STATIC FILES ───────────────────────────────────────────────────────
app.use(express.static('public'));            // Serves index.html from the 'public' folder
app.use('/uploads', express.static(uploadsDir)); // Serves images to the HTML

// ── HELPERS ────────────────────────────────────────────────────────────
function listScreenshots() {
    return fs.readdirSync(uploadsDir)
        .filter(f => /\.(png|jpe?g|gif|webp|bmp)$/i.test(f)) // Only get image files
        .map(f => {
            const full = path.join(uploadsDir, f);
            const stat = fs.statSync(full);
            return {
                filename:  f,
                url:       `/uploads/${encodeURIComponent(f)}`,
                timestamp: stat.mtime.toISOString(),
                _mtime:    stat.mtimeMs,
            };
        })
        .sort((a, b) => b._mtime - a._mtime) // Sort newest first
        .map(({ _mtime, ...rest }) => rest); // Clean up the helper variable
}

// ── API ENDPOINTS ──────────────────────────────────────────────────────
// Receives uploads from the game
app.post('/upload', upload.single('screenshot'), (req, res) => {
    if (!req.file) return res.status(400).json({ error: 'No file received' });
    console.log(`📸 [AUTO-CAPTURE] ${req.file.filename} from ${req.ip}`);
    res.status(200).json({ status: 'success', filename: req.file.filename });
});

// Sends list of screenshots to the HTML page
app.get('/screenshots', (req, res) => {
    try { res.json(listScreenshots()); }
    catch (e) { res.status(500).json({ error: e.message }); }
});

// Sends stats to the HTML page
app.get('/stats', (req, res) => {
    try {
        const shots = listScreenshots();
        res.json({
            total_captures: shots.length,
            latest_capture: shots.length ? shots[0].timestamp : null,
        });
    } catch (e) { res.status(500).json({ error: e.message }); }
});

// ── START SERVER ───────────────────────────────────────────────────────
app.listen(PORT, () => {
    console.log(`🎯 Dashboard      → http://localhost:${PORT}/`);
    console.log(`📂 Storage folder → ${uploadsDir}`);
    console.log(`📸 Upload         → POST http://localhost:${PORT}/upload`);
    console.log(`📊 Stats          → http://localhost:${PORT}/stats`);
});