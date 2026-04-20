import json

def weather_data_analyzer(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    
    max_temp = float('-inf')
    min_temp = float('inf')
    sum_temp = 0
    
    for day in data:
        temp = day['temperature']
        max_temp = max(max_temp, temp)
        min_temp = min(min_temp, temp)
        sum_temp += temp
    
    avg_temp = sum_temp / len(data)
    
    return max_temp, min_temp, avg_temp

# Misol uchun JSON fayl
data = '''
[
    {"date": "2022-01-01", "temperature": 25},
    {"date": "2022-01-02", "temperature": 28},
    {"date": "2022-01-03", "temperature": 22},
    {"date": "2022-01-04", "temperature": 30},
    {"date": "2022-01-05", "temperature": 20}
]
'''

# Faylni o'qib, ma'lumotlarni o'zlashtirib, natijalarni chiqarib beradi
max_temp, min_temp, avg_temp = weather_data_analyzer('data.json')
print(f"Eng yuqori harorat: {max_temp}")
print(f"Eng past harorat: {min_temp}")
print(f"O'rtacha harorat: {avg_temp}")
