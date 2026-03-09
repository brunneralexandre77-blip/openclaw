import { Router } from 'express';
import { db } from '../db/index.js';
import { agents, projectAgents } from '../db/schema.js';
import { eq } from 'drizzle-orm';
import fs from 'fs/promises';
import path from 'path';
import { z } from 'zod';

const router = Router();

const updateAgentSchema = z.object({
  notes: z.string().optional(),
  capabilities: z.array(z.string()).optional(),
});

// GET /api/agents - List all agents
router.get('/', async (_req, res) => {
  try {
    const allAgents = await db.query.agents.findMany({
      orderBy: (agents, { asc }) => [asc(agents.name)],
    });
    
    res.json(allAgents);
  } catch (error) {
    console.error('Error fetching agents:', error);
    res.status(500).json({ error: 'Failed to fetch agents' });
  }
});

// POST /api/agents/sync - Sync agents from openclaw.json
router.post('/sync', async (_req, res) => {
  try {
    const openclawPath = path.join(process.env.HOME || '/tmp', '.openclaw', 'openclaw.json');
    
    let config: any = {};
    try {
      const content = await fs.readFile(openclawPath, 'utf-8');
      config = JSON.parse(content);
    } catch {
      return res.status(404).json({ error: 'openclaw.json not found' });
    }

    const discoveredAgents: string[] = [];
    
    // Extract agents from config
    if (config.agents && Array.isArray(config.agents)) {
      for (const agent of config.agents) {
        const agentId = agent.id || agent.name;
        const existing = await db.query.agents.findFirst({
          where: eq(agents.openclawAgentId, agentId),
        });

        if (!existing) {
          await db.insert(agents).values({
            name: agent.name || agentId,
            openclawAgentId: agentId,
            capabilities: JSON.stringify(agent.capabilities || []),
            status: 'available',
          });
          discoveredAgents.push(agentId);
        }
      }
    }

    res.json({
      message: 'Sync completed',
      discovered: discoveredAgents.length,
      agents: discoveredAgents,
    });
  } catch (error) {
    console.error('Error syncing agents:', error);
    res.status(500).json({ error: 'Failed to sync agents' });
  }
});

// PUT /api/agents/:id - Update agent (notes, capabilities)
router.put('/:id', async (req, res) => {
  try {
    const data = updateAgentSchema.parse(req.body);
    
    const [agent] = await db
      .update(agents)
      .set({
        notes: data.notes,
        capabilities: data.capabilities ? JSON.stringify(data.capabilities) : undefined,
      })
      .where(eq(agents.id, req.params.id))
      .returning();
    
    if (!agent) {
      return res.status(404).json({ error: 'Agent not found' });
    }
    
    res.json(agent);
  } catch (error) {
    if (error instanceof z.ZodError) {
      res.status(400).json({ error: 'Invalid input', details: error.errors });
    } else {
      console.error('Error updating agent:', error);
      res.status(500).json({ error: 'Failed to update agent' });
    }
  }
});

// POST /api/projects/:projectId/agents - Assign agent to project
router.post('/projects/:projectId/agents', async (req, res) => {
  try {
    const { agentId, isPrimary, roleDescription } = req.body;
    
    if (!agentId) {
      return res.status(400).json({ error: 'agentId required' });
    }

    // Check if already assigned
    const existing = await db.query.projectAgents.findFirst({
      where: and(
        eq(projectAgents.projectId, req.params.projectId),
        eq(projectAgents.agentId, agentId)
      ),
    });

    if (existing) {
      return res.status(409).json({ error: 'Agent already assigned to project' });
    }

    // If setting as primary, unset other primaries
    if (isPrimary) {
      await db
        .update(projectAgents)
        .set({ isPrimary: false })
        .where(eq(projectAgents.projectId, req.params.projectId));
    }

    const [assignment] = await db
      .insert(projectAgents)
      .values({
        projectId: req.params.projectId,
        agentId,
        isPrimary: isPrimary || false,
        roleDescription,
      })
      .returning();
    
    res.status(201).json(assignment);
  } catch (error) {
    console.error('Error assigning agent:', error);
    res.status(500).json({ error: 'Failed to assign agent' });
  }
});

// DELETE /api/projects/:projectId/agents/:agentId - Remove agent from project
router.delete('/projects/:projectId/agents/:agentId', async (req, res) => {
  try {
    const result = await db
      .delete(projectAgents)
      .where(
        and(
          eq(projectAgents.projectId, req.params.projectId),
          eq(projectAgents.agentId, req.params.agentId)
        )
      )
      .returning();
    
    if (result.length === 0) {
      return res.status(404).json({ error: 'Assignment not found' });
    }
    
    res.json({ message: 'Agent removed from project' });
  } catch (error) {
    console.error('Error removing agent:', error);
    res.status(500).json({ error: 'Failed to remove agent' });
  }
});

// Helper
function and(...conditions: any[]) {
  return conditions.reduce((acc, c) => acc && c, true);
}

export { router as agentsRouter };
