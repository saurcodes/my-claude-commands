const express = require('express');
const cors = require('cors');
const path = require('path');
const fs = require('fs-extra');
const YTDlpWrap = require('yt-dlp-wrap').default;
const ffmpeg = require('fluent-ffmpeg');
const validator = require('validator');

// Set the PATH to include yt-dlp and system locations
// For Railway/production deployment
if (process.env.NODE_ENV === 'production') {
    process.env.PATH = `/usr/local/bin:/usr/bin:/bin:${process.env.PATH}`;
} else {
    // Local development paths (macOS)
    process.env.PATH = `/opt/homebrew/bin:/Users/saukumar/.local/bin:${process.env.PATH}`;
}

const app = express();
const PORT = process.env.PORT || 3000;
const FRONTEND_URL = process.env.FRONTEND_URL || 'http://localhost:3000';

// Configure CORS for production deployment
const corsOptions = {
    origin: [
        'http://localhost:3000',
        'https://*.pages.dev',
        'https://*.cloudflare.com',
        FRONTEND_URL
    ],
    credentials: true,
    optionsSuccessStatus: 200
};

app.use(cors(corsOptions));
app.use(express.json());
app.use(express.static('public'));

const ytDlp = new YTDlpWrap();
const DOWNLOADS_DIR = path.join(__dirname, 'downloads');
const TEMP_DIR = path.join(__dirname, 'temp');

fs.ensureDirSync(DOWNLOADS_DIR);
fs.ensureDirSync(TEMP_DIR);

const complianceRules = {
    blockedKeywords: [
        'copyrighted', 'official music video', 'warner music', 'sony music',
        'universal music', 'emi music', 'atlantic records'
    ],
    allowedDomains: ['youtube.com', 'youtu.be'],
    maxDurationSeconds: 600 // 10 minutes max
};

function validateYouTubeUrl(url) {
    if (!validator.isURL(url)) {
        return { valid: false, error: 'Invalid URL format' };
    }

    const youtubeDomains = ['youtube.com', 'youtu.be', 'm.youtube.com'];
    const urlObj = new URL(url);

    if (!youtubeDomains.some(domain => urlObj.hostname.includes(domain))) {
        return { valid: false, error: 'URL must be from YouTube' };
    }

    return { valid: true };
}

async function checkCompliance(videoInfo) {
    const title = videoInfo.title.toLowerCase();
    const description = (videoInfo.description || '').toLowerCase();
    const duration = videoInfo.duration;

    for (const keyword of complianceRules.blockedKeywords) {
        if (title.includes(keyword.toLowerCase()) || description.includes(keyword.toLowerCase())) {
            return {
                compliant: false,
                reason: `Content may be copyrighted (contains: "${keyword}")`
            };
        }
    }

    if (duration > complianceRules.maxDurationSeconds) {
        return {
            compliant: false,
            reason: `Video too long (${Math.round(duration/60)} minutes, max 10 minutes allowed)`
        };
    }

    return { compliant: true };
}

function optimizeForRingtone(inputPath, outputPath) {
    return new Promise((resolve, reject) => {
        ffmpeg(inputPath)
            .audioCodec('libmp3lame') // Use libmp3lame instead of mp3
            .audioBitrate('128k')
            .audioFrequency(44100)
            .audioChannels(2)
            .duration(30) // Limit to 30 seconds for ringtone
            .seekInput(0) // Start from beginning
            .on('end', () => resolve(outputPath))
            .on('error', (err) => {
                console.error('FFmpeg error:', err);
                reject(err);
            })
            .save(outputPath);
    });
}

app.get('/', (req, res) => {
    res.json({
        message: 'YouTube Ringtone Converter API',
        version: '1.0.0',
        endpoints: {
            validate: '/api/validate-url',
            convert: '/api/convert',
            download: '/download/:filename'
        },
        status: 'online'
    });
});

app.get('/health', (req, res) => {
    res.json({ status: 'healthy', timestamp: new Date().toISOString() });
});

app.post('/api/validate-url', async (req, res) => {
    try {
        const { url } = req.body;

        const urlValidation = validateYouTubeUrl(url);
        if (!urlValidation.valid) {
            return res.status(400).json({ error: urlValidation.error });
        }

        const videoInfo = await ytDlp.getVideoInfo(url);
        const compliance = await checkCompliance(videoInfo);

        res.json({
            valid: true,
            compliant: compliance.compliant,
            reason: compliance.reason,
            videoInfo: {
                title: videoInfo.title,
                duration: videoInfo.duration,
                thumbnail: videoInfo.thumbnail,
                uploader: videoInfo.uploader
            }
        });

    } catch (error) {
        res.status(500).json({ error: 'Failed to validate URL: ' + error.message });
    }
});

app.post('/api/convert', async (req, res) => {
    try {
        const { url } = req.body;

        const urlValidation = validateYouTubeUrl(url);
        if (!urlValidation.valid) {
            return res.status(400).json({ error: urlValidation.error });
        }

        const videoInfo = await ytDlp.getVideoInfo(url);
        const compliance = await checkCompliance(videoInfo);

        if (!compliance.compliant) {
            return res.status(400).json({
                error: 'Content not compliant',
                reason: compliance.reason
            });
        }

        const tempAudioPath = path.join(TEMP_DIR, `${Date.now()}_audio.%(ext)s`);
        const finalRingtonePath = path.join(DOWNLOADS_DIR, `${Date.now()}_ringtone.mp3`);

        await ytDlp.execPromise([
            url,
            '--extract-audio',
            '--audio-format', 'mp3',
            '--audio-quality', '192K',
            '--embed-metadata',
            '--no-playlist',
            '--output', tempAudioPath
        ]);

        const actualTempPath = tempAudioPath.replace('.%(ext)s', '.mp3');

        const optimizedPath = await optimizeForRingtone(actualTempPath, finalRingtonePath);

        fs.removeSync(actualTempPath);

        const filename = path.basename(optimizedPath);
        res.json({
            success: true,
            downloadUrl: `/download/${filename}`,
            filename: `${videoInfo.title.substring(0, 50)}_ringtone.mp3`
        });

    } catch (error) {
        res.status(500).json({ error: 'Conversion failed: ' + error.message });
    }
});

app.get('/download/:filename', (req, res) => {
    const filename = req.params.filename;
    const filePath = path.join(DOWNLOADS_DIR, filename);

    if (!fs.existsSync(filePath)) {
        return res.status(404).json({ error: 'File not found' });
    }

    res.download(filePath, (err) => {
        if (!err) {
            setTimeout(() => {
                fs.removeSync(filePath);
            }, 300000); // Clean up after 5 minutes
        }
    });
});

app.listen(PORT, () => {
    console.log(`YouTube Ringtone Converter running on port ${PORT}`);
    console.log(`Open http://localhost:${PORT} to use the app`);
});