from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse
from .models import PaymentEvent
from .utils import verify_signature
import json

@api_view(['POST'])
def webhook_payments(request):

    signature = request.headers.get('X-Razorpay-Signature')

    if not signature:
        return Response({"error": "Missing signature"}, status=403)

    raw_body = request.body

    if not verify_signature(raw_body, signature):
        return Response({"error": "Invalid signature"}, status=403)

    try:
        data = json.loads(raw_body)
    except:
        return Response({"error": "Invalid JSON"}, status=400)

    try:
        event_id = data["id"]
        event_type = data["event"]
        payment_id = data["payload"]["payment"]["entity"]["id"]
    except KeyError:
        return Response({"error": "Invalid payload"}, status=400)


    if PaymentEvent.objects.filter(event_id=event_id).exists():
        return Response({"message": "Duplicate ignored"})

    PaymentEvent.objects.create(
        event_id=event_id,
        payment_id=payment_id,
        event_type=event_type,
        payload=data
    )

    return Response({"message": "Event stored"})


@api_view(['GET'])
def get_payment_events(request, payment_id):

    events = PaymentEvent.objects.filter(payment_id=payment_id).order_by('received_at')

    data = [
        {
            "event_type": e.event_type,
            "received_at": e.received_at.isoformat()
        }
        for e in events
    ]

    return Response(data)