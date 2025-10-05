from django.http import HttpResponse
import africastalking
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

    

africastalking.initialize(username=settings.USERNAME, api_key=settings.API_KEY)

# Create your views here.
@csrf_exempt
def yollo(request):
    if request.method == 'POST':
        session_id = request.POST.get("sessionId", "")
        service_code = request.POST.get("serviceCode", "")
        phone_number = request.POST.get("phoneNumber", "")
        text = request.POST.get("text", "").strip()

        level = text.split("*")

        if text == "":
            response = "CON \n"
            response += "99) Triple Data Promo\n"
            response += "0) Gwamo\n"
            response += "1) YOLO Guhamagara\n"
            response += "2) YOLO Internet\n"
            response += "3) Izindi Bundle\n"
            response += "4) DesaDe\n"
            response += "5) Ayo usigaranye\n"
            response += "6) FoLeva\n"
            response += "7) Ihereze\n"
            response += "8) Yolo Star"

        elif text == "99":
            response = "CON Hitamo Icyo Ushaka:\n"
            response += "1) 200Frw=600MB+300MB(Night)/24hrs\n"
            response += "2) 500Frw=2GB+1GB(Night)/24hrs\n"
            response += "3) 1000Frw=2GB+1GB(Night)/7dys\n"
            response += "0) Gusubira inyuma"

        elif text in ["99*1", "99*2", "99*3"]:
            bundles = {
                "99*1": "200Frw = 600MB + 300MB(Night)/24hrs",
                "99*2": "500Frw = 2GB + 1GB(Night)/24hrs",
                "99*3": "1000Frw = 2GB + 1GB(Night)/7dys"
            }
            selected = bundles[text]
            response = f"END Murakoze! Mwaguze {selected} by successfully."

        elif text == "1":
            response = "CON Hitamo Guhamagara Bundle:\n"
            response += "1) 100Frw=15Min/24hrs\n"
            response += "2) 200Frw=40Min/3days\n"
            response += "3) 500Frw=100Min/7days\n"
            response += "0) Gusubira inyuma"

        elif text in ["1*1", "1*2", "1*3"]:
            bundles = {
                "1*1": "100Frw=15Min/24hrs",
                "1*2": "200Frw=40Min/3days",
                "1*3": "500Frw=100Min/7days"
            }
            selected = bundles[text]
            response = f"END Murakoze! Mwaguze {selected} by successfully."

        elif text == "2":
            response = "CON Hitamo YOLO Internet Bundle:\n"
            response += "1) 200Frw=500MB/24hrs\n"
            response += "2) 500Frw=1.5GB/3days\n"
            response += "3) 1000Frw=3GB/7days\n"
            response += "0) Gusubira inyuma"

        elif text in ["2*1", "2*2", "2*3"]:
            bundles = {
                "2*1": "200Frw=500MB/24hrs",
                "2*2": "500Frw=1.5GB/3days",
                "2*3": "1000Frw=3GB/7days"
            }
            selected = bundles[text]
            response = f"END Murakoze! Mwaguze {selected} by successfully."

        elif text == "3":
            response = "CON Hitamo Izindi Bundle:\n"
            response += "1) WhatsApp Pack\n"
            response += "2) TikTok Pack\n"
            response += "3) Social Media Pack\n"
            response += "0) Gusubira inyuma"

        elif text in ["3*1", "3*2", "3*3"]:
            bundles = {
                "3*1": "WhatsApp Pack",
                "3*2": "TikTok Pack",
                "3*3": "Social Media Pack"
            }
            selected = bundles[text]
            response = f"END Mwaguze {selected} by successfully."

        elif text == "4":
            response = "END DesaDe service iri mu myiteguro."

        elif text == "5":
            response = "END Serivisi ya 'Ayo Usigaranye' iri mu bikorwa bya tekinike."

        elif text == "6":
            response = "END FoLeva bundle iri mu myiteguro."

        elif text == "7":
            response = "END Ihereze option iri gukorwa."

        elif text == "8":
            response = "END Yolo Star service iri mu myiteguro."

        else:
            response = "END Icyo wasabye ntikibashije kuboneka. Ongera ugerageze."

        return HttpResponse(response, content_type="text/plain")

    return HttpResponse("END Invalid request method", content_type="text/plain")