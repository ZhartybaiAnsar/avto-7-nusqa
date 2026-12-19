from django.shortcuts import render


def home(request):
    features = ["Көліктерді класы бойынша көру", "Бос көліктерді күн бойынша іздеу", "Көлікті жалдау", "Жалдауды болдырмау", "Бағаны есептеу"]
    return render(request, "home.html", {"features": features})


def cars(request):
    return render(request, "cars.html")


def terms(request):
    return render(request, "terms.html")


def contact(request):
    return render(request, "contact.html")
