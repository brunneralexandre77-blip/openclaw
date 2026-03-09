import { Router } from 'express';
import { exec } from 'child_process';
import { promisify } from 'util';
import { db } from '../db/index.js';
import { fileIndex, settings } from '../db/schema.js';
import { eq } from 'drizzle-orm';
import path from 'path';
import fs from 'fs/promises';

const router = Router();
const execAsync = promisify(exec);

// GET /api/projects/:projectId/files - List files
router.get('/projects/:projectId/files', async (req, res) => {
  try {
    const files = await db.query.fileIndex.findMany({
      where: eq(fileIndex.projectId, req.params.projectId),
      orderBy: [fileIndex.fileName],
    });
    res.json(files);
  } catch (error) {
    console.error('Error fetching files:', error);
    res.status(500).json({ error: 'Failed to fetch files' });
  }
});

// GET /api/projects/:projectId/files/search - Search files
router.get('/projects/:projectId/files/search', async (req, res) => {
  try {
    const { q } = req.query;
    if (!q) {
      return res.json([]);
    }

    const files = await db.query.fileIndex.findMany({
      where: eq(fileIndex.projectId, req.params.projectId),
    });

    const filtered = files.filter(f => 
      f.fileName?.toLowerCase().includes((q as string).toLowerCase())
    );

    res.json(filtered);
  } catch (error) {
    console.error('Error searching files:', error);
    res.status(500).json({ error: 'Failed to search files' });
  }
});

// POST /api/files/open-folder - Open folder in OS
router.post('/open-folder', async (req, res) => {
  try {
    const { path: folderPath } = req.body;
    
    if (!folderPath) {
      return res.status(400).json({ error: 'Path required' });
    }

    // Validate path is within allowed roots
    const allowedRoots = req.app.locals.config?.allowedRoots || [
      path.join(process.env.HOME || '/tmp', '.openclaw', 'workspace')
    ];
    
    const resolved = path.resolve(folderPath);
    const isAllowed = allowedRoots.some((root: string) => 
      resolved.startsWith(path.resolve(root))
    );

    if (!isAllowed) {
      return res.status(403).json({ error: 'Path not in allowlist' });
    }

    // Check if path exists
    try {
      await fs.access(resolved);
    } catch {
      return res.status(404).json({ error: 'Path not found' });
    }

    // Open folder
    const platform = process.platform;
    let command: string;
    
    if (platform === 'darwin') {
      command = `open "${resolved}"`;
    } else if (platform === 'linux') {
      command = `xdg-open "${resolved}"`;
    } else if (platform === 'win32') {
      command = `explorer "${resolved}"`;
    } else {
      return res.status(500).json({ error: 'Unsupported platform' });
    }

    await execAsync(command);
    res.json({ message: 'Folder opened' });
  } catch (error) {
    console.error('Error opening folder:', error);
    res.status(500).json({ error: 'Failed to open folder' });
  }
});

// GET /api/files/preview - Preview file contents
router.get('/preview', async (req, res) => {
  try {
    const { path: filePath } = req.query;
    
    if (!filePath || typeof filePath !== 'string') {
      return res.status(400).json({ error: 'Path required' });
    }

    // Validate path
    const allowedRoots = req.app.locals.config?.allowedRoots || [
      path.join(process.env.HOME || '/tmp', '.openclaw', 'workspace')
    ];
    
    const resolved = path.resolve(filePath);
    const isAllowed = allowedRoots.some((root: string) => 
      resolved.startsWith(path.resolve(root))
    );

    if (!isAllowed) {
      return res.status(403).json({ error: 'Path not in allowlist' });
    }

    // Check file size (limit to 1MB for preview)
    const stats = await fs.stat(resolved);
    if (stats.size > 1024 * 1024) {
      return res.status(400).json({ error: 'File too large for preview' });
    }

    // Read file
    const content = await fs.readFile(resolved, 'utf-8');
    res.json({ content, size: stats.size });
  } catch (error) {
    console.error('Error previewing file:', error);
    res.status(500).json({ error: 'Failed to preview file' });
  }
});

export { router as filesRouter };
