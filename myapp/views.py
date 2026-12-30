from django.db import IntegrityError, transaction
from django.http import HttpResponse, HttpResponseBadRequest, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_http_methods
from .models import Order, Reservation
def order_detail(request, order_id):
    if len(order_id) != 6 or not order_id.isdigit():
        return HttpResponseBadRequest("Order ID must contain exactly 6 digits.")
    try:
        order = Order.objects.get(order_id=order_id)
    except Order.DoesNotExist:
        return JsonResponse({"error": "Order not found"}, status=404)
    return JsonResponse({"order_id": order.order_id})
@require_http_methods(["GET", "POST"])
def reserve(request, restaurant_id):
    if request.method == "GET":
        return render(request, "myapp/reservation_form.html", {"restaurant_id": restaurant_id})
    reservation_date = request.POST.get("reservation_date", "").strip()
    time_slot = request.POST.get("time_slot", "").strip()
    if not reservation_date or not time_slot:
        return render(request, "myapp/reservation_form.html", {
            "restaurant_id": restaurant_id,
            "error": "Choose a date and time slot.",
            "reservation_date": reservation_date,
            "time_slot": time_slot,
        }, status=400)
    try:
        with transaction.atomic():
            Reservation.objects.create(
                restaurant_id=restaurant_id,
                reservation_date=reservation_date,
                time_slot=time_slot,
            )
    except (IntegrityError, ValueError):
        return render(request, "myapp/reservation_form.html", {
            "restaurant_id": restaurant_id,
            "error": "That restaurant already has a reservation for this date and time.",
            "reservation_date": reservation_date,
            "time_slot": time_slot,
        }, status=409)
    return HttpResponse("Reservation confirmed", status=201)
