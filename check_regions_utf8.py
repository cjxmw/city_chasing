import re

with open("game.html", "r", encoding="utf-8") as f:
    content = f.read()

start = content.find("var ADJACENT_CITIES = {")
end = content.find("};", start) + 2
adjacent_section = content[start:end]

pattern = r"'([^']+)':\s*\[([^\]]+)\]"
matches = re.findall(pattern, adjacent_section)

adjacent_dict = {}
for city, neighbors in matches:
    neighbor_list = [n.strip().strip("'") for n in neighbors.split(',') if n.strip()]
    adjacent_dict[city] = neighbor_list

def check_pair(city1, city2):
    if city1 not in adjacent_dict:
        return f"[ERR] {city1} not found"
    if city2 not in adjacent_dict:
        return f"[ERR] {city2} not found"
    if city2 not in adjacent_dict[city1]:
        return f"[MISS] {city1} -> {city2}"
    if city1 not in adjacent_dict[city2]:
        return f"[MISS] {city2} -> {city1}"
    return None

all_checks = [
    # Heilongjiang
    ('大兴安岭地区', '呼伦贝尔市'),
    ('大兴安岭地区', '黑河市'),
    ('大兴安岭地区', '齐齐哈尔市'),
    ('佳木斯市', '哈尔滨市'),
    ('佳木斯市', '绥化市'),
    ('牡丹江市', '哈尔滨市'),
    ('哈尔滨市', '佳木斯市'),
    ('哈尔滨市', '长春市'),
    ('大庆市', '白城市'),
    
    # Jilin
    ('长春市', '哈尔滨市'),
    ('长春市', '辽源市'),
    ('四平市', '沈阳市'),
    ('四平市', '通辽市'),
    ('四平市', '松原市'),
    ('辽源市', '长春市'),
    ('通化市', '延边州'),
    ('通化市', '丹东市'),
    ('白山市', '丹东市'),
    ('松原市', '四平市'),
    ('松原市', '通辽市'),
    ('白城市', '通辽市'),
    
    # Inner Mongolia East
    ('呼伦贝尔市', '锡林郭勒盟'),
    ('兴安盟', '赤峰市'),
    ('通辽市', '四平市'),
    ('赤峰市', '兴安盟'),
    ('锡林郭勒盟', '呼伦贝尔市'),
]

errors = []
for c1, c2 in all_checks:
    result = check_pair(c1, c2)
    if result:
        errors.append(result)

with open("check_results.txt", "w", encoding="utf-8") as f:
    if errors:
        f.write(f"Found {len(errors)} issues:\n")
        for e in errors:
            f.write(f"  {e}\n")
    else:
        f.write("No issues found\n")

print(f"Found {len(errors)} issues. Results written to check_results.txt")
