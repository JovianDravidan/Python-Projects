day = str(input("Whats the day today: "))

while day != "stop":
  
  match day:
    case "saturday" | "sunday" :
      print("Its a weekend day")
    case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
      print("Its a business day")
    case _:
      print("Invalid Day")
  day = str(input("Whats the day today: "))
