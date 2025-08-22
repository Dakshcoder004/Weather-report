import requests

api_key="5d92b24493fcd45589a95b867c049bf1"

user_input= input("enter city:")


weather_data = requests.get(
    f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=imperial&APPID={api_key}")


if weather_data.json()['cod'] =='400':
    print("No city found")
else:
    weather = weather_data.json()['weather'][0]['main']
    temp = round(weather_data.json()['main']['temp'])

    print(f"the weather is in {user_input} is : {weather}")
    print(f"the temperature in {user_input} is: {temp}F")



