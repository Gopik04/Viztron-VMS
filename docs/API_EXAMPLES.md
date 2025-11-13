# API Usage Examples

## Authentication

### Login

```bash
curl -X POST http://localhost:8000/api/auth/users/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "password123"
  }'
```

Response:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com",
    "role": "admin"
  }
}
```

## Visits

### Pre-register Visit

```bash
curl -X POST http://localhost:8000/api/visits/pre-register/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "visitor_data": {
      "first_name": "John",
      "last_name": "Doe",
      "email": "john@example.com",
      "phone": "1234567890",
      "id_number": "ID123456"
    },
    "purpose": "Business meeting",
    "expected_arrival": "2024-01-15T10:00:00Z"
  }'
```

### Verify Token (QR Code)

```bash
curl -X POST http://localhost:8000/api/visits/VISIT_ID/verify-token/ \
  -H "Content-Type: application/json" \
  -d '{
    "token": "qr-token-string"
  }'
```

### Check In

```bash
curl -X POST http://localhost:8000/api/visits/VISIT_ID/checkin/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Check Out

```bash
curl -X POST http://localhost:8000/api/visits/VISIT_ID/checkout/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Approve Visit

```bash
curl -X POST http://localhost:8000/api/visits/VISIT_ID/approve/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Reject Visit

```bash
curl -X POST http://localhost:8000/api/visits/VISIT_ID/reject/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "reason": "Not available at requested time"
  }'
```

## Deliveries

### Create Delivery

```bash
curl -X POST http://localhost:8000/api/deliveries/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "company_name": "ABC Delivery",
    "delivery_person_name": "Jane Smith",
    "phone": "9876543210",
    "items_description": "Office supplies",
    "expected_arrival": "2024-01-15T14:00:00Z"
  }'
```

### Mark Delivery Arrived

```bash
curl -X POST http://localhost:8000/api/deliveries/DELIVERY_ID/arrive/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Devices

### Register Device

```bash
curl -X POST http://localhost:8000/api/devices/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "kiosk-001",
    "name": "Main Entrance Kiosk",
    "device_type": "kiosk",
    "location": "Main Entrance",
    "capabilities": {
      "camera": true,
      "printer": false
    }
  }'
```

### Device Heartbeat

```bash
curl -X POST http://localhost:8000/api/devices/kiosk-001/heartbeat/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "metrics": {
      "cpu": 45,
      "memory": 60,
      "disk": 70
    }
  }'
```

## Reports

### Dashboard Stats

```bash
curl -X GET http://localhost:8000/api/reports/dashboard/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Export Visits CSV

```bash
curl -X GET "http://localhost:8000/api/exports/visits/csv/?start_date=2024-01-01&end_date=2024-01-31" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -o visits_export.csv
```

## Python Client Example

```python
import requests

BASE_URL = "http://localhost:8000/api"

# Login
response = requests.post(f"{BASE_URL}/auth/users/login/", json={
    "username": "admin",
    "password": "password123"
})
data = response.json()
access_token = data["access"]

headers = {"Authorization": f"Bearer {access_token}"}

# Get visits
response = requests.get(f"{BASE_URL}/visits/", headers=headers)
visits = response.json()

# Export CSV
response = requests.get(
    f"{BASE_URL}/exports/visits/csv/",
    headers=headers,
    params={"start_date": "2024-01-01", "end_date": "2024-01-31"}
)
with open("visits.csv", "wb") as f:
    f.write(response.content)
```

