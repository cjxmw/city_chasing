import re

with open('game.html', 'r', encoding='utf-8') as f:
    html = f.read()

script_match = re.search(r'<script>(.*?)</script>', html, re.DOTALL)
if not script_match:
    print('找不到script')
    exit(1)

script = script_match.group(1)

# 提取ADJACENT_CITIES
adj_match = re.search(r'var ADJACENT_CITIES = (\{.*?\n\});', script, re.DOTALL)
if not adj_match:
    print('找不到ADJACENT_CITIES')
    exit(1)

adj_str = adj_match.group(1)

# 手动解析JavaScript对象
ADJACENT = {}
lines = adj_str.split('\n')
for line in lines:
    line = line.strip()
    if not line or line == '{' or line == '}':
        continue
    # 匹配 '城市名': ['城市1', '城市2', ...],
    m = re.match(r"'([^']+)':\s*\[(.*)\],?", line)
    if m:
        city = m.group(1)
        neighbors_str = m.group(2)
        neighbors = re.findall(r"'([^']+)'", neighbors_str)
        ADJACENT[city] = neighbors

cities = list(ADJACENT.keys())
print(f'总城市数: {len(cities)}')

# 检查对称性
missing = []  # A->B存在，但B->A不存在
notfound = []  # A的邻居B不存在于城市列表中

for cityA in cities:
    neighborsA = ADJACENT[cityA]
    for cityB in neighborsA:
        if cityB not in ADJACENT:
            notfound.append((cityA, cityB))
            continue
        neighborsB = ADJACENT[cityB]
        if cityA not in neighborsB:
            missing.append((cityA, cityB))

print(f'不存在的邻居: {len(notfound)}')
if notfound:
    for a, b in notfound[:20]:
        print(f'  {a} -> {b} (不存在)')

print(f'不对称的相邻: {len(missing)}')
if missing:
    for a, b in missing[:30]:
        print(f'  {a} -> {b} 存在，但 {b} -> {a} 不存在')
