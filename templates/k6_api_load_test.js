// Grafana k6 API load-testing starter (smoke | load | stress | spike).
// Usage:
//   k6 run -e TARGET_URL=http://127.0.0.1:8000/api/health -e PROFILE=smoke k6_api_load_test.js
//   k6 run -e TARGET_URL=http://127.0.0.1:8000/api/health -e PROFILE=load k6_api_load_test.js
// Never point stress/spike profiles at production or third-party hosts without explicit approval.

import http from 'k6/http';
import { check, sleep } from 'k6';

const TARGET_URL = __ENV.TARGET_URL || 'http://127.0.0.1:8000/api/health';
const PROFILE = (__ENV.PROFILE || 'smoke').toLowerCase();

const PROFILES = {
  smoke: [
    { duration: '15s', target: 2 },
  ],
  load: [
    { duration: '30s', target: 25 },
    { duration: '1m', target: 25 },
    { duration: '20s', target: 0 },
  ],
  stress: [
    { duration: '30s', target: 50 },
    { duration: '1m', target: 150 },
    { duration: '30s', target: 0 },
  ],
  spike: [
    { duration: '10s', target: 5 },
    { duration: '20s', target: 200 },
    { duration: '30s', target: 5 },
    { duration: '10s', target: 0 },
  ],
};

export const options = {
  stages: PROFILES[PROFILE] || PROFILES.smoke,
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<200'],
  },
};

export default function () {
  const res = http.get(TARGET_URL, {
    headers: { Accept: 'application/json' },
    timeout: '5s',
  });
  check(res, {
    'status is 2xx': (r) => r.status >= 200 && r.status < 300,
    'body non-empty': (r) => Boolean(r.body && r.body.length > 0),
  });
  sleep(0.2);
}
