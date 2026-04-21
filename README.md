# Payment Webhook System (Django REST API)

##  Overview

This project implements a minimal webhook listener system for handling payment status updates (Razorpay-like payloads).

It supports:

* Secure webhook validation using HMAC SHA256
* Idempotent event processing
* Storage of payment events
* Retrieval of payment history

---

##  Tech Stack

* Python
* Django
* Django REST Framework
* SQLite
---

##  Setup Instructions

```bash

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Server will start at:
http://127.0.0.1:8000/

---

##  Webhook Endpoint

POST /webhook/payments

### Headers:

X-Razorpay-Signature: TEST_SIGNATURE
Content-Type: application/json

### Example:

```bash
curl -X POST http://localhost:8000/webhook/payments \
-H "Content-Type: application/json" \
-H "X-Razorpay-Signature: TEST_SIGNATURE" \
-d @mock_payloads/payment_authorized.json
```

---

##  Fetch Payment Events

GET /payments/{payment_id}/events

### Example:

```bash
curl http://localhost:8000/payments/pay_014/events
```

---

##  Features Implemented

*  Webhook receiver
*  Signature validation (HMAC SHA256)
*  Invalid request handling
*  Idempotency (duplicate prevention)
*  Database storage
*  Event history retrieval
*  Chronological sorting

---

##  Mock Payloads

Located in:
mock_payloads/

Includes:

* payment_authorized.json
* payment_failed.json
* payment_captured.json

---

##  Security

* Webhook requests validated using shared secret
* Invalid or missing signatures rejected

