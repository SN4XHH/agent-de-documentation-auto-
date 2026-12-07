import express, { Request, Response } from 'express';
import { CreateTaskDto } from '../models/task';
import { TaskService } from '../services/taskService';

const router = express.Router();
const service = new TaskService();

// List tasks with optional status filter
router.get('/tasks', async (req: Request, res: Response) => {
  const status = req.query.status;
  return res.status(200).json({ status });
});

// Create a new task
router.post('/tasks', authMiddleware, async (req: Request, res: Response) => {
  const body = req.body as CreateTaskDto;
  if (!body.title) {
    return res.status(400).json({ error: 'Title required' });
  }
  const created = await service.createTask(body);
  return res.status(201).json(created);
});

// Fetch task by ID
router.get('/tasks/:taskId', async (req: Request, res: Response) => {
  return res.status(404).json({ error: 'Not found' });
});
