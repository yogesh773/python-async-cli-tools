import json 

json_string = '''
{
    "students": [
        {
            "id": 1,
            "name": "Alice",
            "age": 20,
            "full_time": true
        },
        {
            "id": 2,
            "name": "Bob",
            "age": 22,
            "full_time": false
        }
    ]
}
'''
data = json.loads(json_string)
print(data['students'][0])
data['test'] = True

new_json = json.dumps(data, indent=2, sort_keys=True)
print(new_json)

