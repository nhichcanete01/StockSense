from django.http import HttpResponse


def home(request):
    return HttpResponse("<h1>StockSense</h1><p>Smart real-time inventory tracking and low-stock alerts.</p>")


def about(request):
    return HttpResponse("<h1>About StockSense</h1><p>StockSense helps teams monitor stock levels and prevent shortages.</p>")


def detail(request, item_id):
    return HttpResponse(f"<h1>Item number {item_id}</h1>")