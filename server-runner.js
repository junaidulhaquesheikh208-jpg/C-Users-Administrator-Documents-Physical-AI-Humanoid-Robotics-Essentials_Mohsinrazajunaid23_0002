// server-runner.js - Direct server runner to bypass npm script issues

// Load environment variables
require('dotenv').config();

// Import express and other required modules
const express = require('express');
const cors = require('cors');
const helmet = require('helmet');

// Create Express app
const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(helmet());
app.use(cors());
app.use(express.json({ limit: '10mb' }));
app.use(express.urlencoded({ extended: true }));

// Request logging middleware
app.use((req, res, next) => {
  console.log(`${new Date().toISOString()} - ${req.method} ${req.path}`);
  next();
});

// Health check endpoint
app.get('/health', (req, res) => {
  res.status(200).json({ status: 'OK', timestamp: new Date().toISOString() });
});

// Import and use routes (require them as CommonJS modules)
try {
  const { contentRoutes } = require('./src/routes/content');
  const { userRoutes } = require('./src/routes/user');
  const { aiRoutes } = require('./src/routes/ai');
  
  app.use('/api/content', contentRoutes);
  app.use('/api/user', userRoutes);
  app.use('/api/ai', aiRoutes);
} catch (error) {
  console.error('Error loading routes:', error.message);
  console.error('Make sure all route files exist and are properly exported');
}

// Error handling middleware
app.use((err, req, res, next) => {
  console.error('Error:', err);
  res.status(err.status || 500).json({
    error: {
      message: err.message || 'Internal Server Error',
      ...(process.env.NODE_ENV === 'development' && { stack: err.stack })
    }
  });
});

// 404 handler
app.use('*', (req, res) => {
  res.status(404).json({ error: 'Route not found' });
});

// Start the server
app.listen(PORT, () => {
  console.log(`Physical-AI Textbook API server running on port ${PORT}`);
  console.log(`Environment: ${process.env.NODE_ENV || 'development'}`);
});

module.exports = app;