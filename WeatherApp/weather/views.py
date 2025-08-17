from django.shortcuts import render
import requests

def weather(request):
    data = {}
    if request.method == 'POST':
        city = request.POST.get('city')
        source = "http://api.openweathermap.org/data/2.5/weather?q={}&units=imperial&appid=bf5b06386fc6fe1f46e9f6b0810e7ceb"
        list_of_data = requests.get(source.format(city)).json()
        data['city'] = city  

        # Si la API no devuelve un 200, hay error
        if list_of_data.get("cod") != 200:
            data['error'] = list_of_data.get("message", "Ciudad no encontrada")
        else:
            data['country_code'] = str(list_of_data.get('sys', {}).get('country', 'N/A'))
            data['coordinate'] = f"{list_of_data.get('coord', {}).get('lon', 'N/A')} {list_of_data.get('coord', {}).get('lat', 'N/A')}"
            data['temp'] = round((list_of_data.get('main', {}).get('temp', 0) - 32) * 5.0/9.0, 2)
            data['humidity'] = str(list_of_data.get('main', {}).get('humidity', 'N/A'))

    return render(request, "weather.html", data)
