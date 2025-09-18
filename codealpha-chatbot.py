def chatbot():
    while True:
      user_input=input("Your response=").lower()
      if user_input=="hello" or  user_input=="hi":
        print("Bot:Hello")
      elif user_input=="how are you":
        print("Bot:I'm fine, Thank you")
      elif user_input=="what is your name":
        print("Bot:I'm a simple chatbot")
      elif user_input=="thanks":
        print("Bot:You're Welcome ")
      elif user_input=="bye":
        print("Bot:Bye, see you again")
        break
      else:
        print("Bot:I'm sorry, I can't understand")
chatbot()