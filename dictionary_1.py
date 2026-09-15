
Mydreamcar ={
    "name":"FORD",
    "model":"2026",
    "type": "rapptor",
    " release": True

}
print(Mydreamcar)

Newworld={
    "descricption":"learn new lesson ",
    "icon_code":" developer_program",
    "id": "aa234bb-bb5567cc-dd789ee",
    "name":"Personal Software Developer",
    "popular":False,
    "recommended": " 16-45 Years"
}
print(Newworld)

myCarname = Mydreamcar["name"]
print(myCarname)
 
myCarmodel = Mydreamcar.get("model")
print(myCarmodel)

myCartype = Mydreamcar.get("type")
print(myCartype)

ChangeItems = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 2000
}
ChangeItems["year"] = 2026
print(ChangeItems)

ChangeItem = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 2020
}
ChangeItem.update({"color": "black"})
print(ChangeItem)

