# import requests

# from django.shortcuts import redirect
# from user_agents import parse

# from .models import Visitor


# def get_client_ip(request):
#     x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")

#     if x_forwarded_for:
#         return x_forwarded_for.split(",")[0].strip()

#     return request.META.get("REMOTE_ADDR")


# def track(request, token=None):

#     ip = get_client_ip(request)

#     ua = parse(request.META.get("HTTP_USER_AGENT", ""))

#     browser = ua.browser.family
#     operating_system = ua.os.family
#     device = ua.device.family

#     city = ""
#     region = ""
#     country = ""
#     postal = ""
#     latitude = ""
#     longitude = ""
#     timezone = ""
#     isp = ""
#     organization = ""

#     try:
#         response = requests.get(
#             f"http://ip-api.com/json/{ip}",
#             timeout=10
#         )

#         print("Status:", response.status_code)
#         print(response.text)

#         if response.status_code == 200:

#             data = response.json()

#             if data.get("status") == "success":

#                 city = data.get("city", "")
#                 region = data.get("regionName", "")
#                 country = data.get("country", "")
#                 postal = data.get("zip", "")

#                 latitude = data.get("lat", "")
#                 longitude = data.get("lon", "")

#                 timezone = data.get("timezone", "")

#                 isp = data.get("isp", "")
#                 organization = data.get("org", "")

#     except Exception as e:
#         print("API ERROR:", e)
#         print(request.META.get("HTTP_USER_AGENT"))









#     print("City:", city)
#     print("Region:", region)
#     print("Country:", country)
#     print("Postal:", postal)
#     print("Latitude:", latitude)
#     print("Longitude:", longitude)
#     print("Timezone:", timezone)
#     print("ISP:", isp)
#     print("Organization:", organization)
#     print("Browser:", browser)
#     print("OS:", operating_system)
#     print("Device:", device)   
#     Visitor.objects.create(
#         token=token or "",
#         ip_address=ip,
#         city=city,
#         region=region,
#         country=country,
#         postal=postal,
#         latitude=latitude,
#         longitude=longitude,
#         timezone=timezone,
#         isp=isp,
#         organization=organization,
#         browser=browser,
#         operating_system=operating_system,
#         device=device,
#         user_agent=request.META.get("HTTP_USER_AGENT", "")
#     )

#     return redirect("https://google.com")



import random
import string

import requests

from django.shortcuts import redirect
from django.urls import reverse
from user_agents import parse

from .models import Visitor


def get_client_ip(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")

    if x_forwarded_for:
        return x_forwarded_for.split(",")[0].strip()

    return request.META.get("REMOTE_ADDR")


def generate_random_token(length=6):
    while True:
        token = ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
        if not Visitor.objects.filter(token=token).exists():
            return token


def track(request, token=None):

    # If no token is provided (e.g. hitting /tracker/ directly),
    # auto-generate a unique token and redirect to the tokenized URL.
    if not token:
        new_token = generate_random_token()
        return redirect(reverse("track_token", kwargs={"token": new_token}))

    ip = get_client_ip(request)

    ua = parse(request.META.get("HTTP_USER_AGENT", ""))

    browser = ua.browser.family
    operating_system = ua.os.family
    device = ua.device.family

    city = ""
    region = ""
    country = ""
    postal = ""
    latitude = ""
    longitude = ""
    timezone = ""
    isp = ""
    organization = ""

    try:
        response = requests.get(
            f"http://ip-api.com/json/{ip}",
            timeout=10
        )

        print("Status:", response.status_code)
        print(response.text)

        if response.status_code == 200:

            data = response.json()

            if data.get("status") == "success":

                city = data.get("city", "")
                region = data.get("regionName", "")
                country = data.get("country", "")
                postal = data.get("zip", "")

                latitude = data.get("lat", "")
                longitude = data.get("lon", "")

                timezone = data.get("timezone", "")

                isp = data.get("isp", "")
                organization = data.get("org", "")

    except Exception as e:
        print("API ERROR:", e)
        print(request.META.get("HTTP_USER_AGENT"))

    print("City:", city)
    print("Region:", region)
    print("Country:", country)
    print("Postal:", postal)
    print("Latitude:", latitude)
    print("Longitude:", longitude)
    print("Timezone:", timezone)
    print("ISP:", isp)
    print("Organization:", organization)
    print("Browser:", browser)
    print("OS:", operating_system)
    print("Device:", device)
    Visitor.objects.create(
        token=token or "",
        ip_address=ip,
        city=city,
        region=region,
        country=country,
        postal=postal,
        latitude=latitude,
        longitude=longitude,
        timezone=timezone,
        isp=isp,
        organization=organization,
        browser=browser,
        operating_system=operating_system,
        device=device,
        user_agent=request.META.get("HTTP_USER_AGENT", "")
    )

    return redirect("https://google.com")