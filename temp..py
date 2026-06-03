t = int(input("Enter the temperature in Celsius: "))
if t > 30:
    print("It's a hot day. So, wear a half-sleeve shirt.")

elif t > 20:
    print("It's a nice day. So, wear a t-shirt.")

elif t > 10:
    print("It's a bit cold. So, wear a jacket.")

elif t > -50:
    print("It's a cold day. So, wear a coat and sweater.")

else:
    print("Invalid temperature.")