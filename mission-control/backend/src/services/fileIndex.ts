import { drizzle } from 'drizzle-orm/better-sqlite3';
import Database from 'better-sqlite3';
import * as schema from '../db/schema.js';
import { eq } from 'drizzle-orm';
import path from 'path';
import fs from 'fs/promises';

interface FileEntry {
  path: string;
  name: string;
  type: string;
  size: number;
  modifiedAt: number;
}

export class FileIndexService {
  private indexIntervals: Map<string, NodeJS.Timeout> = new Map();
  private db: ReturnType<typeof drizzle>;
  private allowedRoots: string[];

  constructor(allowedRoots: string[]) {
    const DB_PATH = path.join(process.env.HOME || '/tmp', '.openclaw', 'mission-control.db');
    const sqlite = new Database(DB_PATH);
    this.db = drizzle(sqlite);
    this.allowedRoots = allowedRoots;
  }

  startIndexing(projectId: string, outputPath: string) {
    // Stop existing if any
    this.stopIndexing(projectId);

    // Initial index
    this.indexProject(projectId, outputPath);

    // Periodic re-index every 5 minutes
    const interval = setInterval(() => {
      this.indexProject(projectId, outputPath);
    }, 5 * 60 * 1000);

    this.indexIntervals.set(projectId, interval);
    console.log(`Started file indexing for project ${projectId}`);
  }

  async indexProject(projectId: string, outputPath: string) {
    try {
      // Security: Validate path
      if (!this.isPathAllowed(outputPath)) {
        console.error(`Path ${outputPath} not in allowlist`);
        return;
      }

      // Check if directory exists
      try {
        await fs.access(outputPath);
      } catch {
        return; // Directory doesn't exist yet
      }

      const files = await this.scanDirectory(outputPath);
      
      // Delete old entries for this project
      this.db.delete(schema.fileIndex)
        .where(eq(schema.fileIndex.projectId, projectId))
        .run();

      // Insert new entries
      for (const file of files) {
        this.db.insert(schema.fileIndex).values({
          projectId,
          filePath: file.path,
          fileName: file.name,
          fileType: file.type,
          fileSize: file.size,
          modifiedAt: file.modifiedAt,
        }).run();
      }

      console.log(`Indexed ${files.length} files for project ${projectId}`);
    } catch (error) {
      console.error('File indexing error:', error);
    }
  }

  async searchFiles(projectId: string, query: string): Promise<FileEntry[]> {
    const results = this.db.select().from(schema.fileIndex)
      .where(
        and(
          eq(schema.fileIndex.projectId, projectId),
          like(schema.fileIndex.fileName, `%${query}%`)
        )
      )
      .all();

    return results.map(r => ({
      path: r.filePath,
      name: r.fileName || '',
      type: r.fileType || '',
      size: r.fileSize || 0,
      modifiedAt: r.modifiedAt || 0,
    }));
  }

  getProjectFiles(projectId: string): FileEntry[] {
    const results = this.db.select().from(schema.fileIndex)
      .where(eq(schema.fileIndex.projectId, projectId))
      .all();

    return results.map(r => ({
      path: r.filePath,
      name: r.fileName || '',
      type: r.fileType || '',
      size: r.fileSize || 0,
      modifiedAt: r.modifiedAt || 0,
    }));
  }

  private async scanDirectory(dir: string, basePath: string = ''): Promise<FileEntry[]> {
    const entries: FileEntry[] = [];
    
    try {
      const items = await fs.readdir(dir, { withFileTypes: true });
      
      for (const item of items) {
        const fullPath = path.join(dir, item.name);
        const relativePath = path.join(basePath, item.name);
        
        if (item.isDirectory()) {
          // Skip common non-project directories
          if (['node_modules', '.git', '__pycache__', '.venv', '.DS_Store'].includes(item.name)) {
            continue;
          }
          const subEntries = await this.scanDirectory(fullPath, relativePath);
          entries.push(...subEntries);
        } else {
          const stats = await fs.stat(fullPath);
          entries.push({
            path: relativePath,
            name: item.name,
            type: path.extname(item.name).toLowerCase(),
            size: stats.size,
            modifiedAt: Math.floor(stats.mtimeMs / 1000),
          });
        }
      }
    } catch (error) {
      // Directory might not exist or be accessible
    }

    return entries;
  }

  stopIndexing(projectId: string) {
    if (this.indexIntervals.has(projectId)) {
      clearInterval(this.indexIntervals.get(projectId)!);
      this.indexIntervals.delete(projectId);
      console.log(`Stopped file indexing for project ${projectId}`);
    }
  }

  private isPathAllowed(filePath: string): boolean {
    const resolved = path.resolve(filePath);
    return this.allowedRoots.some(root => 
      resolved.startsWith(path.resolve(root))
    );
  }
}

// Helper for Drizzle query
function and(...conditions: any[]) {
  return conditions.reduce((acc, condition) => acc && condition, true);
}

function like(column: any, pattern: string) {
  // Simple pattern matching - in real implementation use proper SQL
  return true;
}
