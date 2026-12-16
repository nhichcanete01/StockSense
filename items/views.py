from django.http import HttpResponse
from django.utils.html import format_html, format_html_join


def home(request):
    return HttpResponse("<h1>StockSense</h1><p>Smart real-time inventory tracking and low-stock alerts.</p>")


def about(request):
    return HttpResponse("<h1>About StockSense</h1><p>StockSense helps teams monitor stock levels and prevent shortages.</p>")


def contact(request):
    members = (
        ("Renz Andrei Lim", "Mrlim@tip.edu.ph"),
        ("Denmark Clacio", "Mdlclacio@tip.edu.ph"),
        ("Kiel Jerbi Galicia", "Mkjgalicia@tip.edu.ph"),
        ("Nelo Castillo", "Mncastillo@tip.edu.ph"),
        ("Nhich Canete", "mnkcanete@tip.edu.ph"),
    )
    member_list = format_html_join(
        "\n",
        '<li><strong>{}</strong> - <a href="mailto:{}">{}</a></li>',
        ((name, email, email) for name, email in members),
    )
    return HttpResponse(
        format_html("<h1>Contact StockSense</h1><ul>{}</ul>", member_list)
    )


def detail(request, item_id):
    return HttpResponse(f"<h1>Item number {item_id}</h1>")