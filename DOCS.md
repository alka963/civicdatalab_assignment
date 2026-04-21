# API Documentation

---

##  POST /webhook/payments

### Description

Receives webhook events from payment providers and stores them securely.

---

### Request Headers

* X-Razorpay-Signature (required)

---

### Request Body

JSON payload (Razorpay-like)

---

### Behavior

* Validates signature
* Parses payload
* Stores event in database
* Prevents duplicate events

---

### Responses

####  Success

```json
{
  "message": "Event stored"
}
```

####  Errors

* 403 Forbidden

```json
{
  "error": "Missing signature"
}
```

```json
{
  "error": "Invalid signature"
}
```

* 400 Bad Request

```json
{
  "error": "Invalid JSON"
}
```

```json
{
  "error": "Invalid payload"
}
```

---

##  GET /payments/{payment_id}/events

### Description

Fetches all events related to a specific payment.

---

### Response

```json
[
  {
    "event_type": "payment_authorized",
    "received_at": "2025-07-08T12:00:00Z"
  }
]
```

---

### Behavior

* Returns all events for given payment_id
* Sorted by received_at

---

##  Idempotency

* Each event is uniquely identified by event_id
* Duplicate events are ignored

---

##  Storage

* Events stored in database with full payload
* Timestamp recorded as received_at
