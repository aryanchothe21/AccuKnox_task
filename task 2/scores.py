import requests
import matplotlib.pyplot as plt

url = "https://raw.githubusercontent.com/aryanchothe21/AccuKnox_task/refs/heads/main/students.json"
response = requests.get(url,timeout=10)
students = response.json()

print(students)

names=[]
scores=[]

for student in students:
    names.append(student["name"])
    scores.append(student["score"])

print("Names:", names)
print("Scores:", scores)

average=sum(scores)/len(scores)
print("Average score",round(average,2))

plt.bar(names, scores)
plt.axhline(average, color='red', linestyle='--', label=f'Average:{average:.1f}')
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Test Scores")
plt.legend()
plt.savefig("scores_chart.png")
plt.show()

try:
    response=requests.get(url,timeout=10)
    response.raise_for_status()
    students=response.json()
except requests.exceptions.RequestException as e:
    print("Error fetching data:", e)
    exit()
