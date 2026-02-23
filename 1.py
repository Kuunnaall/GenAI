from datetime import datetime
import webbrowser

greet_msgs = ["hi", "hello", "hey" , "hi there"]
date_msgs = ["date", "today", "what is the date"]
time_msgs = ["time", "what is the time"]
site_msgs = ["youtube", "google", "facebook", "instagram", "twitter", "cybervidya"]

chat = True

while chat:
    user_msg = input("Enter your message: ").lower()
    if user_msg in greet_msgs:
        print("Hello! How may I help you?")
    elif user_msg in date_msgs:
        print(f"Today's date is: {datetime.now().date()}")
    elif user_msg in time_msgs:
        print(f"Current time is: {datetime.now().time().strftime("%I:%M:%S %p")}")
    elif user_msg in site_msgs:
        webbrowser.open(f"https://www.{user_msg}.com")
    elif user_msg == "bye":
        print("Bye! Have a great day!")
        chat = False
    elif "calculate" in user_msg:
        expression=user_msg.split()[-1]
        result=eval(expression)
        print("Result is: ",result)
    else:
        print("I don't understand")