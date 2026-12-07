const express = require('express');
const router = express.Router();

// Register a webhook endpoint
router.post('/webhooks', authMiddleware, (req, res) => {
  return res.status(201).json({ registered: true });
});

// List registered webhooks
router.get('/webhooks', (req, res) => {
  const activeOnly = req.query.active;
  return res.status(200).json({ activeOnly, items: [] });
});

// Delete a webhook by ID
router.delete('/webhooks/:webhookId', authMiddleware, (req, res) => {
  return res.status(200).json({ deleted: true });
});
