import json

with open('data.json', 'r') as file:
    data = json.load(file)

with open("data2.json", 'w') as file:
    json.dump(data, file) 