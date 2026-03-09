import { Router } from 'express';
import { db } from '../db/index.js';
import { settings } from '../db/schema.js';
import { eq } from 'drizzle-orm';
import fs from 'fs/promises';
import path from 'path';

const router = Router();

// GET /api/settings - Get all settings
router.get('/', async (_req, res) => {
  try {
    const allSettings = await db.query.settings.findMany();
    const settingsMap = Object.fromEntries(
      allSettings.map(s => [s.key, s.value])
    );
    res.json(settingsMap);
  } catch (error) {
    console.error('Error fetching settings:', error);
    res.status(500).json({ error: 'Failed to fetch settings' });
  }
});

// PUT /api/settings - Update settings
router.put('/', async (req, res) => {
  try {
    const updates = req.body;
    
    for (const [key, value] of Object.entries(updates)) {
      await db.insert(settings)
        .values({ key, value: value as string })
        .onConflictDoUpdate({
          target: settings.key,
          set: { value: value as string, updatedAt: new Date() },
        });
    }
    
    res.json({ message: 'Settings updated' });
  } catch (error) {
    console.error('Error updating settings:', error);
    res.status(500).json({ error: 'Failed to update settings' });
  }
});

// GET /api/settings/openclaw-config - Read openclaw.json
router.get('/openclaw-config', async (_req, res) => {
  try {
    const configPath = path.join(process.env.HOME || '/tmp', '.openclaw', 'openclaw.json');
    
    try {
      const content = await fs.readFile(configPath, 'utf-8');
      const config = JSON.parse(content);
      res.json(config);
    } catch {
      res.status(404).json({ error: 'openclaw.json not found' });
    }
  } catch (error) {
    console.error('Error reading openclaw config:', error);
    res.status(500).json({ error: 'Failed to read config' });
  }
});

export { router as settingsRouter };
