import { get as getItem, set as setItem } from 'idb-keyval';
import api from './api';

const QUEUE_KEY = 'offline_queue';

export async function addToQueue(action) {
  const queue = await getItem(QUEUE_KEY) || [];
  queue.push({
    ...action,
    id: Date.now(),
    timestamp: new Date().toISOString(),
  });
  await setItem(QUEUE_KEY, queue);
}

export async function getQueue() {
  return await getItem(QUEUE_KEY) || [];
}

export async function clearQueue() {
  await setItem(QUEUE_KEY, []);
}

export async function processQueue() {
  const queue = await getQueue();
  if (queue.length === 0) return;

  const processed = [];
  const failed = [];

  for (const action of queue) {
    try {
      let response;
      
      switch (action.type) {
        case 'CHECKIN':
          response = await api.post(`/api/visits/${action.visitId}/checkin/`);
          break;
        case 'CHECKOUT':
          response = await api.post(`/api/visits/${action.visitId}/checkout/`);
          break;
        case 'CREATE_VISIT':
          response = await api.post('/api/visits/', action.data);
          break;
        default:
          console.warn('Unknown action type:', action.type);
          continue;
      }
      
      processed.push(action.id);
    } catch (error) {
      if (error.response && error.response.status >= 500) {
        // Server error, keep in queue
        failed.push(action);
      } else {
        // Client error, remove from queue
        processed.push(action.id);
      }
    }
  }

  // Remove processed items
  const remaining = queue.filter(
    item => !processed.includes(item.id) && !failed.some(f => f.id === item.id)
  );
  await setItem(QUEUE_KEY, remaining);

  return { processed: processed.length, failed: failed.length };
}

