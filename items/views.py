from django.shortcuts import render


def home(request):
    return render(request, "items/home.html")


def about(request):
    return render(request, "items/about.html")


def contact(request):
    members = (
        ("Renz Andrei Lim", "Mrlim@tip.edu.ph"),
        ("Denmark Clacio", "Mdlclacio@tip.edu.ph"),
        ("Kiel Jerbi Galicia", "Mkjgalicia@tip.edu.ph"),
        ("Nelo Castillo", "Mncastillo@tip.edu.ph"),
        ("Nhich Canete", "mnkcanete@tip.edu.ph"),
    )
    return render(request, "items/contact.html", {"members": members})


def detail(request, item_id):
    return render(request, "items/detail.html", {"item_id": item_id})