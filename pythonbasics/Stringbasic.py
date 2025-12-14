
#1
name="yosHiTha kandhasamy"
print(name.lower())         #yoshitha kandhasamy
print(name.upper())         #YOSHITHA KANDHASAMY
print(name.capitalize())    ##Yoshitha kandhasamy
print(name.title())         #Yoshitha Kandhasamy

#2
ph="2399999922"
masked=ph[:2]+"******"+ph[-2:]
print(masked)
##23******22

#3
song="Shape oF yoU"
artist="YOyo sAmy"
formatted=f"{song.title()} - {artist.title()}"
print(formatted)
##Shape Of You - Yoyo Samy

#4
loc="Annur"
replaced=loc.replace("Annur","OKP")
print(replaced)
##OKP

#5
msg="Your booking id is : UB345K.Please refer it"
booking_id=msg.split(":")[1].split(".")[0].strip()
print(booking_id)
##UB345K

#6
p_msg="use zomoto12 to get offer"
if "zomoto12" in p_msg:
    print("Offer applied")
##Offer applied

#7
feedback="Ride was jouful"
print("Position of ride is:",feedback.find("Ride"))
##Position of ride is: 0

#8
_Name='yoshitha kandhasamy'
first_letter="".join([word[0].upper() for word in name.split()])
print(first_letter)
##YK

#9
air="     summa    "
print(air.strip())
##summa

#10
word="summa oru naal la fire  "
count=len(word.split())
print("Number of words:",count)
##Number of words: 5

