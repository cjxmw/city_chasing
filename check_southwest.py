import re

with open("game.html", "r", encoding="utf-8") as f:
    content = f.read()

start = content.find("var ADJACENT_CITIES = {")
end = content.find("};", start) + 2
adjacent_section = content[start:end]

pattern = r"'([^']+)':\s*\[([^\]]+)\]"
matches = re.findall(pattern, adjacent_section)

southwest_cities = [
    # 云南省
    '昆明市', '曲靖市', '玉溪市', '保山市', '昭通市', '丽江市', '普洱市', '临沧市',
    '楚雄州', '红河州', '文山州', '西双版纳州', '大理州', '德宏州', '怒江州', '迪庆州',
    # 四川省
    '成都市', '绵阳市', '德阳市', '广元市', '遂宁市', '内江市', '乐山市', '南充市',
    '眉山市', '宜宾市', '广安市', '达州市', '雅安市', '巴中市', '资阳市', '阿坝州',
    '甘孜州', '凉山州',
    # 贵州省
    '贵阳市', '六盘水市', '遵义市', '安顺市', '毕节市', '铜仁市', '黔西南州', '黔东南州', '黔南州',
    # 重庆市
    '重庆市'
]

adjacent_dict = {}
for city, neighbors in matches:
    if city in southwest_cities:
        neighbor_list = [n.strip().strip("'") for n in neighbors.split(',') if n.strip()]
        adjacent_dict[city] = neighbor_list

print("=== 西南地区城市相邻关系 ===")
for city in southwest_cities:
    if city in adjacent_dict:
        neighbors = adjacent_dict[city]
        sw_neighbors = [n for n in neighbors if n in southwest_cities]
        print(f"{city}: {sw_neighbors}")
    else:
        print(f"{city}: 未找到")

print("\n=== 检查可能遗漏的相邻关系 ===")
check_list = [
    ('大理州', '普洱市'),
    ('普洱市', '楚雄州'),
    ('西双版纳州', '红河州'),
    ('红河州', '楚雄州'),
    ('文山州', '曲靖市'),
    ('楚雄州', '普洱市'),
    ('曲靖市', '文山州'),
    ('成都市', '遂宁市'),
    ('遂宁市', '成都市'),
    ('凉山州', '楚雄州'),
    ('黔东南州', '湘西州'),
    ('重庆市', '成都市'),
    ('重庆市', '绵阳市'),
    ('重庆市', '遂宁市'),
    ('重庆市', '内江市'),
    ('重庆市', '泸州市'),
    ('重庆市', '宜宾市'),
    ('重庆市', '广安市'),
    ('重庆市', '达州市'),
    ('重庆市', '巴中市'),
    ('重庆市', '资阳市'),
    ('重庆市', '贵阳市'),
    ('重庆市', '遵义市'),
    ('重庆市', '毕节市'),
]

missing = []
for city1, city2 in check_list:
    if city1 not in adjacent_dict or city2 not in adjacent_dict[city1]:
        missing.append((city1, city2))

if missing:
    print(f"发现 {len(missing)} 个可能遗漏的相邻关系:")
    for c1, c2 in missing:
        print(f"  {c1} - {c2}")
else:
    print("未发现遗漏的相邻关系")
