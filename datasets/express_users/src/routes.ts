import express, { Request, Response } from 'express';
import { CreateUserDto } from './types';

const router = express.Router();

// List all users
router.get('/users', async (req: Request, res: Response) => {
  return res.status(200).json([]);
});

// Create a user account
router.post('/users', authMiddleware, async (req: Request, res: Response) => {
  const payload = req.body as CreateUserDto;
  return res.status(201).json(payload);
});
