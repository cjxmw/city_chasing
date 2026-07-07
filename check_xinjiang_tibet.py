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

print("=== Xinjiang Region ===")
xinjiang_checks = [
    ('伊犁州', '博尔塔拉州'),
    ('伊犁州', '塔城地区'),
    ('伊犁州', '巴音郭楞州'),
    ('伊犁州', '阿克苏地区'),
    ('博尔塔拉州', '伊犁州'),
    ('博尔塔拉州', '昌吉州'),
    ('塔城地区', '伊犁州'),
    ('塔城地区', '克拉玛依市'),
    ('塔城地区', '昌吉州'),
    ('塔城地区', '阿勒泰地区'),
    ('克拉玛依市', '塔城地区'),
    ('克拉玛依市', '昌吉州'),
    ('克拉玛依市', '石河子市'),
    ('昌吉州', '乌鲁木齐市'),
    ('昌吉州', '克拉玛依市'),
    ('昌吉州', '博尔塔拉州'),
    ('昌吉州', '塔城地区'),
    ('昌吉州', '石河子市'),
    ('昌吉州', '吐鲁番市'),
    ('昌吉州', '哈密市'),
    ('乌鲁木齐市', '昌吉州'),
    ('乌鲁木齐市', '吐鲁番市'),
    ('吐鲁番市', '乌鲁木齐市'),
    ('吐鲁番市', '昌吉州'),
    ('吐鲁番市', '哈密市'),
    ('吐鲁番市', '巴音郭楞州'),
    ('哈密市', '吐鲁番市'),
    ('哈密市', '巴音郭楞州'),
    ('哈密市', '酒泉市'),
    ('巴音郭楞州', '吐鲁番市'),
    ('巴音郭楞州', '哈密市'),
    ('巴音郭楞州', '阿克苏地区'),
    ('巴音郭楞州', '和田地区'),
    ('阿克苏地区', '巴音郭楞州'),
    ('阿克苏地区', '伊犁州'),
    ('阿克苏地区', '克孜勒苏州'),
    ('阿克苏地区', '喀什地区'),
    ('阿克苏地区', '和田地区'),
    ('克孜勒苏州', '阿克苏地区'),
    ('克孜勒苏州', '喀什地区'),
    ('喀什地区', '阿克苏地区'),
    ('喀什地区', '克孜勒苏州'),
    ('喀什地区', '和田地区'),
    ('喀什地区', '阿里地区'),
    ('和田地区', '喀什地区'),
    ('和田地区', '巴音郭楞州'),
    ('和田地区', '阿克苏地区'),
    ('和田地区', '阿里地区'),
    ('阿勒泰地区', '塔城地区'),
    ('阿勒泰地区', '昌吉州'),
]

errors = []
for c1, c2 in xinjiang_checks:
    result = check_pair(c1, c2)
    if result:
        errors.append(result)

if errors:
    print(f"Found {len(errors)} issues:")
    for e in errors:
        print(f"  {e}")
else:
    print("No issues found")

print("\n=== Tibet Region ===")
tibet_checks = [
    ('拉萨市', '山南市'),
    ('拉萨市', '日喀则市'),
    ('拉萨市', '林芝市'),
    ('拉萨市', '那曲市'),
    ('山南市', '拉萨市'),
    ('山南市', '日喀则市'),
    ('山南市', '林芝市'),
    ('日喀则市', '拉萨市'),
    ('日喀则市', '山南市'),
    ('日喀则市', '那曲市'),
    ('日喀则市', '阿里地区'),
    ('林芝市', '拉萨市'),
    ('林芝市', '山南市'),
    ('林芝市', '昌都市'),
    ('林芝市', '那曲市'),
    ('林芝市', '怒江州'),
    ('林芝市', '迪庆州'),
    ('昌都市', '林芝市'),
    ('昌都市', '那曲市'),
    ('昌都市', '玉树州'),
    ('昌都市', '甘孜州'),
    ('昌都市', '迪庆州'),
    ('那曲市', '拉萨市'),
    ('那曲市', '日喀则市'),
    ('那曲市', '昌都市'),
    ('那曲市', '阿里地区'),
    ('那曲市', '林芝市'),
    ('阿里地区', '日喀则市'),
    ('阿里地区', '那曲市'),
    ('阿里地区', '和田地区'),
    ('阿里地区', '喀什地区'),
]

errors = []
for c1, c2 in tibet_checks:
    result = check_pair(c1, c2)
    if result:
        errors.append(result)

if errors:
    print(f"Found {len(errors)} issues:")
    for e in errors:
        print(f"  {e}")
else:
    print("No issues found")

print("\n=== Qinghai Region ===")
qinghai_checks = [
    ('西宁市', '海东市'),
    ('西宁市', '海北州'),
    ('西宁市', '海南州'),
    ('西宁市', '黄南州'),
    ('海东市', '西宁市'),
    ('海东市', '海北州'),
    ('海东市', '海南州'),
    ('海东市', '黄南州'),
    ('海东市', '兰州市'),
    ('海北州', '西宁市'),
    ('海北州', '海东市'),
    ('海北州', '海南州'),
    ('海南州', '西宁市'),
    ('海南州', '海东市'),
    ('海南州', '海北州'),
    ('海南州', '黄南州'),
    ('海南州', '果洛州'),
    ('黄南州', '西宁市'),
    ('黄南州', '海东市'),
    ('黄南州', '海南州'),
    ('黄南州', '果洛州'),
    ('黄南州', '甘南州'),
    ('果洛州', '海南州'),
    ('果洛州', '黄南州'),
    ('果洛州', '玉树州'),
    ('果洛州', '海西州'),
    ('果洛州', '阿坝州'),
    ('果洛州', '甘孜州'),
    ('果洛州', '甘南州'),
    ('玉树州', '果洛州'),
    ('玉树州', '海西州'),
    ('玉树州', '昌都市'),
    ('海西州', '果洛州'),
    ('海西州', '玉树州'),
    ('海西州', '酒泉市'),
]

errors = []
for c1, c2 in qinghai_checks:
    result = check_pair(c1, c2)
    if result:
        errors.append(result)

if errors:
    print(f"Found {len(errors)} issues:")
    for e in errors:
        print(f"  {e}")
else:
    print("No issues found")
