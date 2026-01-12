const express = require('express');
const Redis = require('ioredis');
const app = express();
const port = 3000;


const redis = new Redis({
  host: 'redis', 
  port: 6379
});

app.use(express.json());


app.get('/', async (req, res) => {
  try {
    
    const visits = await redis.incr('visits');
    console.log(`Visits updated: ${visits}`);
    
    res.json({
      service: 'Auth-NodeJS',
      status: 'Healthy',
      visits: visits
    });
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Redis connection failed' });
  }
});

app.listen(port, () => {
  console.log(`Auth Service running on port ${port}`);
});