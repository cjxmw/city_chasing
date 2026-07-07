import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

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

print("=== Taiwan Province ===")
taiwan_checks = [
    ('台北市', '新北市'),
    ('台北市', '桃园市'),
    ('新北市', '基隆市'),
    ('新北市', '宜兰县'),
    ('新北市', '桃园市'),
    ('桃园市', '新竹县'),
    ('桃园市', '苗栗县'),
    ('新竹市', '新竹县'),
    ('新竹县', '苗栗县'),
    ('苗栗县', '台中市'),
    ('台中市', '彰化县'),
    ('台中市', '南投县'),
    ('彰化县', '云林县'),
    ('彰化县', '南投县'),
    ('云林县', '嘉义县'),
    ('云林县', '南投县'),
    ('南投县', '嘉义县'),
    ('南投县', '花莲县'),
    ('嘉义市', '嘉义县'),
    ('嘉义县', '台南市'),
    ('台南市', '高雄市'),
    ('台南市', '屏东县'),
    ('高雄市', '屏东县'),
    ('屏东县', '台东县'),
    ('台东县', '花莲县'),
    ('花莲县', '宜兰县'),
    ('宜兰县', '基隆市'),
    ('基隆市', '新北市'),
]

errors = []
for c1, c2 in taiwan_checks:
    result = check_pair(c1, c2)
    if result:
        errors.append(result)

if errors:
    print(f"Found {len(errors)} issues:")
    for e in errors:
        print(f"  {e}")
else:
    print("No issues found")

print("\n=== Hainan Province ===")
hainan_checks = [
    ('海口市', '文昌市'),
    ('海口市', '澄迈县'),
    ('海口市', '定安县'),
    ('海口市', '琼海市'),
    ('文昌市', '琼海市'),
    ('琼海市', '万宁市'),
    ('琼海市', '定安县'),
    ('琼海市', '屯昌县'),
    ('万宁市', '琼中县'),
    ('万宁市', '陵水县'),
    ('定安县', '屯昌县'),
    ('屯昌县', '澄迈县'),
    ('屯昌县', '琼中县'),
    ('澄迈县', '儋州市'),
    ('儋州市', '临高县'),
    ('儋州市', '昌江县'),
    ('儋州市', '白沙县'),
    ('临高县', '儋州市'),
    ('昌江县', '东方市'),
    ('昌江县', '白沙县'),
    ('昌江县', '乐东县'),
    ('东方市', '白沙县'),
    ('东方市', '乐东县'),
    ('白沙县', '乐东县'),
    ('白沙县', '五指山市'),
    ('白沙县', '琼中县'),
    ('乐东县', '三亚市'),
    ('乐东县', '五指山市'),
    ('乐东县', '保亭县'),
    ('五指山市', '保亭县'),
    ('五指山市', '琼中县'),
    ('保亭县', '三亚市'),
    ('保亭县', '陵水县'),
    ('三亚市', '陵水县'),
    ('三亚市', '三沙市'),
    ('陵水县', '琼中县'),
    ('琼中县', '五指山市'),
    ('三沙市', '三亚市'),
]

errors = []
for c1, c2 in hainan_checks:
    result = check_pair(c1, c2)
    if result:
        errors.append(result)

if errors:
    print(f"Found {len(errors)} issues:")
    for e in errors:
        print(f"  {e}")
else:
    print("No issues found")
