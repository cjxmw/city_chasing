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

print("=== Heilongjiang Province ===")
heilongjiang_checks = [
    ('大兴安岭地区', '呼伦贝尔市'),
    ('大兴安岭地区', '黑河市'),
    ('黑河市', '大兴安岭地区'),
    ('黑河市', '呼伦贝尔市'),
    ('黑河市', '伊春市'),
    ('黑河市', '齐齐哈尔市'),
    ('黑河市', '绥化市'),
    ('伊春市', '黑河市'),
    ('伊春市', '佳木斯市'),
    ('伊春市', '鹤岗市'),
    ('伊春市', '双鸭山市'),
    ('伊春市', '绥化市'),
    ('鹤岗市', '伊春市'),
    ('鹤岗市', '佳木斯市'),
    ('鹤岗市', '双鸭山市'),
    ('佳木斯市', '伊春市'),
    ('佳木斯市', '鹤岗市'),
    ('佳木斯市', '双鸭山市'),
    ('佳木斯市', '七台河市'),
    ('佳木斯市', '哈尔滨市'),
    ('佳木斯市', '绥化市'),
    ('双鸭山市', '伊春市'),
    ('双鸭山市', '鹤岗市'),
    ('双鸭山市', '佳木斯市'),
    ('双鸭山市', '七台河市'),
    ('双鸭山市', '鸡西市'),
    ('七台河市', '佳木斯市'),
    ('七台河市', '双鸭山市'),
    ('七台河市', '鸡西市'),
    ('七台河市', '哈尔滨市'),
    ('七台河市', '牡丹江市'),
    ('鸡西市', '双鸭山市'),
    ('鸡西市', '七台河市'),
    ('鸡西市', '牡丹江市'),
    ('牡丹江市', '七台河市'),
    ('牡丹江市', '鸡西市'),
    ('牡丹江市', '哈尔滨市'),
    ('牡丹江市', '延边州'),
    ('哈尔滨市', '佳木斯市'),
    ('哈尔滨市', '七台河市'),
    ('哈尔滨市', '牡丹江市'),
    ('哈尔滨市', '绥化市'),
    ('哈尔滨市', '长春市'),
    ('哈尔滨市', '大庆市'),
    ('绥化市', '黑河市'),
    ('绥化市', '伊春市'),
    ('绥化市', '佳木斯市'),
    ('绥化市', '哈尔滨市'),
    ('绥化市', '大庆市'),
    ('绥化市', '齐齐哈尔市'),
    ('绥化市', '松原市'),
    ('齐齐哈尔市', '黑河市'),
    ('齐齐哈尔市', '绥化市'),
    ('齐齐哈尔市', '大庆市'),
    ('齐齐哈尔市', '呼伦贝尔市'),
    ('齐齐哈尔市', '兴安盟'),
    ('齐齐哈尔市', '白城市'),
    ('大庆市', '哈尔滨市'),
    ('大庆市', '绥化市'),
    ('大庆市', '齐齐哈尔市'),
    ('大庆市', '松原市'),
    ('大庆市', '白城市'),
]

errors = []
for c1, c2 in heilongjiang_checks:
    result = check_pair(c1, c2)
    if result:
        errors.append(result)

if errors:
    print(f"Found {len(errors)} issues:")
    for e in errors:
        print(f"  {e}")
else:
    print("No issues found")

print("\n=== Jilin Province ===")
jilin_checks = [
    ('长春市', '哈尔滨市'),
    ('长春市', '吉林市'),
    ('长春市', '四平市'),
    ('长春市', '辽源市'),
    ('长春市', '松原市'),
    ('吉林市', '长春市'),
    ('吉林市', '四平市'),
    ('吉林市', '辽源市'),
    ('吉林市', '通化市'),
    ('吉林市', '白山市'),
    ('吉林市', '延边州'),
    ('四平市', '长春市'),
    ('四平市', '吉林市'),
    ('四平市', '辽源市'),
    ('四平市', '铁岭市'),
    ('四平市', '沈阳市'),
    ('四平市', '通辽市'),
    ('四平市', '松原市'),
    ('辽源市', '长春市'),
    ('辽源市', '吉林市'),
    ('辽源市', '四平市'),
    ('辽源市', '通化市'),
    ('通化市', '吉林市'),
    ('通化市', '辽源市'),
    ('通化市', '白山市'),
    ('通化市', '延边州'),
    ('通化市', '丹东市'),
    ('白山市', '吉林市'),
    ('白山市', '通化市'),
    ('白山市', '延边州'),
    ('白山市', '丹东市'),
    ('延边州', '吉林市'),
    ('延边州', '通化市'),
    ('延边州', '白山市'),
    ('延边州', '牡丹江市'),
    ('延边州', '鸡西市'),
    ('松原市', '长春市'),
    ('松原市', '四平市'),
    ('松原市', '大庆市'),
    ('松原市', '绥化市'),
    ('松原市', '白城市'),
    ('松原市', '通辽市'),
    ('白城市', '松原市'),
    ('白城市', '齐齐哈尔市'),
    ('白城市', '大庆市'),
    ('白城市', '兴安盟'),
    ('白城市', '通辽市'),
]

errors = []
for c1, c2 in jilin_checks:
    result = check_pair(c1, c2)
    if result:
        errors.append(result)

if errors:
    print(f"Found {len(errors)} issues:")
    for e in errors:
        print(f"  {e}")
else:
    print("No issues found")

print("\n=== Inner Mongolia (East) ===")
inner_mongolia_checks = [
    ('呼伦贝尔市', '大兴安岭地区'),
    ('呼伦贝尔市', '黑河市'),
    ('呼伦贝尔市', '齐齐哈尔市'),
    ('呼伦贝尔市', '兴安盟'),
    ('呼伦贝尔市', '锡林郭勒盟'),
    ('兴安盟', '呼伦贝尔市'),
    ('兴安盟', '齐齐哈尔市'),
    ('兴安盟', '白城市'),
    ('兴安盟', '通辽市'),
    ('兴安盟', '赤峰市'),
    ('通辽市', '兴安盟'),
    ('通辽市', '赤峰市'),
    ('通辽市', '白城市'),
    ('通辽市', '松原市'),
    ('通辽市', '四平市'),
    ('通辽市', '阜新市'),
    ('通辽市', '朝阳市'),
    ('赤峰市', '通辽市'),
    ('赤峰市', '兴安盟'),
    ('赤峰市', '锡林郭勒盟'),
    ('赤峰市', '承德市'),
    ('赤峰市', '朝阳市'),
    ('锡林郭勒盟', '呼伦贝尔市'),
    ('锡林郭勒盟', '赤峰市'),
    ('锡林郭勒盟', '张家口市'),
    ('锡林郭勒盟', '乌兰察布市'),
]

errors = []
for c1, c2 in inner_mongolia_checks:
    result = check_pair(c1, c2)
    if result:
        errors.append(result)

if errors:
    print(f"Found {len(errors)} issues:")
    for e in errors:
        print(f"  {e}")
else:
    print("No issues found")
