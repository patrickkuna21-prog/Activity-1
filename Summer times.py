temperature=float(input("Enter the current temperature in °C:"))
if temperature >= 25:
    print("it's warm! You can wear light and soft clothes.")
elif 15 <= temperature> 25:
    print("It's moderate. You can wear something comfortable but too light.")
else:
    print("It's cold! Better wear warm clothes like a jacket or pullover.")