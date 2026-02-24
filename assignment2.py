
name = "Swathi c s Naidu"
age = 25
course = "Generative AI"
college = "PES Shimoga"
email = "sannvinaidu2929@gmail.com"


width = 40


print("╔" + "═" * width + "╗")


title = "STUDENT BIO CARD"
print("║" + title.center(width) + "║")
print("╠" + "═" * width + "╣")
print("║ " + f"Name    : {name}".ljust(width - 1) + "║")
print("║ " + f"Age     : {age} years".ljust(width - 1) + "║")
print("║ " + f"Course  : {course}".ljust(width - 1) + "║")
print("║ " + f"College : {college}".ljust(width - 1) + "║")
print("║ " + f"Email   : {email}".ljust(width - 1) + "║")
print("╚" + "═" * width + "╝")