from django.http import HttpResponse;
from django.views.decorators.csrf import csrf_exempt
from .models import RLT;
from glavniDeo.main import pribaviProizvod;
import json;


# Create your views here.
@csrf_exempt
def PronadjiProizvod(zahtev):
    dekodiranZahtev = json.loads(zahtev.body.decode());
    greska = "Nema greske, uspesno dodat proizvod !"
    # print(dekodiranZahtev["link"]);
    # proizvod = pribaviProizvod(dekodiranZahtev["link"]);
    # RLT.objects.create(**proizvod);
    try:
        proizvod = pribaviProizvod(dekodiranZahtev["link"]);
        RLT.objects.create(**proizvod);
    except:
        greska="Greska se negde pojavila, proveri gde !"


    return HttpResponse(greska);
