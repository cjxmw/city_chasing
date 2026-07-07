import re

with open("game.html", "r", encoding="utf-8") as f:
    content = f.read()

start = content.find("var ADJACENT_CITIES = {")
end = content.find("};", start) + 2

adjacent_section = content[start:end]

pattern = r"'([^']+)':\s*\[([^\]]+)\]"
matches = re.findall(pattern, adjacent_section)

cities = []
for match in matches:
    cities.append(match[0])

print(f"总城市数: {len(cities)}")
with open("cities_list.txt", "w", encoding="utf-8") as f:
    for city in sorted(cities):
        f.write(city + "\n")
print("已生成 cities_list.txt")
