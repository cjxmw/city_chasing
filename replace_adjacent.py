with open("game.html", "r", encoding="utf-8") as f:
    content = f.read()

with open("adjacent_cities_new.js", "r", encoding="utf-8") as f:
    new_adjacent = f.read()

start = content.find("var ADJACENT_CITIES = {")
end = content.find("};", start) + 2

new_content = content[:start] + new_adjacent + content[end:]

with open("game.html", "w", encoding="utf-8") as f:
    f.write(new_content)

print("替换完成")
