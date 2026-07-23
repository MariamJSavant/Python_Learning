# phone_number="+49 (176) 123-4567"
# print(phone_number.replace("+","00").replace("(","").replace(")","").replace(" ","").replace("-",""))


text="968-Maria, ( D@t@ Engineer );; 27y  "

name=text[4:9].lower()
role=text[13:26].replace("@","a").lower()
age=text[31:33].lower()
output=f"Name: {name}| Role: {role}| Age: {age}".lower()
print(output)