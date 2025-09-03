import tkinter as tk
from tkinter import messagebox
import requests

API_KEY = "8d1a054d616533a77b6b54d9754bb16a"  # Get free key from https://openweathermap.org/api

def get_weather():
    city = city_entry.get()
    if city == "":
        messagebox.showwarning("Input Error", "Please enter a city name")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        messagebox.showerror("Error", "City not found!")
        return

    temp = data["main"]["temp"]
    weather = data["weather"][0]["description"].capitalize()
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]

    result_label.config(
        text=f"🌍 {city.capitalize()}\n"
             f"🌡 Temp: {temp}°C\n"
             f"⛅ {weather}\n"
             f"💧 Humidity: {humidity}%\n"
             f"🌬 Wind: {wind} m/s"
    )

# GUI Window
root = tk.Tk()
root.title("Weather App")
root.geometry("300x350")
root.resizable(False, False)

# Widgets
title_label = tk.Label(root, text="🌤 Weather App", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 12), justify="center")
city_entry.pack(pady=5)

get_button = tk.Button(root, text="Get Weather", command=get_weather, font=("Arial", 12), bg="lightblue")
get_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=20)

# Run app
root.mainloop()
