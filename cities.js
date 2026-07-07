/**
 * 城市卡牌游戏 - 城市数据模块
 * 包含中国所有省份的城市信息和玩家默认名称
 */

// 默认玩家名称
const DEFAULT_NAMES = ['Whale','CRH380BL-3562','Sirius North','猎奇凤爱莉'];

// 省份城市数据

    const 直辖市和特区 = [
      {name: '北京市', hp: 52073, red: 3, green: 0, blue: 3, yellow: 3},
      {name: '上海市', hp: 56709, red: 3, green: 1, blue: 3, yellow: 1},
      {name: '天津市', hp: 18540, red: 2, green: 0, blue: 0, yellow: 2},
      {name: '重庆市', hp: 33758, red: 2, green: 3, blue: 2, yellow: 3},
      {name: '香港特别行政区', hp: 30520, red: 2, green: 1, blue: 3, yellow: 2},
      {name: '澳门特别行政区', hp: 3718, red: 1, green: 0, blue: 1, yellow: 2},
    ];

    const 河北省 = [
      {name: '石家庄市', hp: 8652, red: 1, green: 0, blue: 0, yellow: 2},
      {name: '唐山市', hp: 10450, red: 0, green: 0, blue: 3},
      {name: '秦皇岛市', hp: 2200, red: 2, green: 0, blue: 0},
      {name: '邯郸市', hp: 4920, red: 1, green: 0, blue: 0},
      {name: '邢台市', hp: 2801, red: 0, green: 0, blue: 0},
      {name: '保定市', hp: 5003, red: 1, green: 0, blue: 1},
      {name: '张家口市', hp: 1971, red: 1, green: 1, blue: 0},
      {name: '承德市', hp: 2002, red: 2, green: 1, blue: 0},
      {name: '沧州市', hp: 4931, red: 1, green: 0, blue: 0},
      {name: '廊坊市', hp: 4041, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '衡水市', hp: 2012, red: 2, green: 0, blue: 0},
      {name: '雄安新区', hp: 527, red: 0, green: 1, blue: 2}
    ];

    const 山西省 = [
      {name: '太原市', hp: 5382, red: 0, green: 1, blue: 0, yellow: 2},
      {name: '大同市', hp: 1815, red: 1, green: 1, blue: 0},
      {name: '阳泉市', hp: 871, red: 1, green: 0, blue: 0},
      {name: '长治市', hp: 2558, red: 0, green: 1, blue: 0},
      {name: '晋城市', hp: 2430, red: 1, green: 0, blue: 0},
      {name: '朔州市', hp: 1304, red: 0, green: 0, blue: 0},
      {name: '忻州市', hp: 1330, red: 2, green: 1, blue: 0},
      {name: '吕梁市', hp: 2575, red: 0, green: 1, blue: 0},
      {name: '晋中市', hp: 2463, red: 1, green: 0, blue: 0},
      {name: '临汾市', hp: 2439, red: 0, green: 2, blue: 0, yellow: 1},
      {name: '运城市', hp: 2248, red: 2, green: 0, blue: 0}
    ];

    const 内蒙古自治区 = [
      {name: '呼和浩特市', hp: 4278, red: 0, green: 1, blue: 1},
      {name: '包头市', hp: 4712, red: 0, green: 0, blue: 3},
      {name: '乌海市', hp: 541, red: 0, green: 0, blue: 0},
      {name: '赤峰市', hp: 2407, red: 0, green: 0, blue: 0},
      {name: '呼伦贝尔市', hp: 1750, red: 0, green: 3, blue: 1},
      {name: '兴安盟', hp: 850, red: 0, green: 0, blue: 0},
      {name: '通辽市', hp: 1738, red: 0, green: 0, blue: 0},
      {name: '锡林郭勒盟', hp: 1290, red: 2, green: 0, blue: 0},
      {name: '乌兰察布市', hp: 1260, red: 0, green: 0, blue: 0},
      {name: '鄂尔多斯市', hp: 6122, red: 1, green: 0, blue: 2},
      {name: '巴彦淖尔市', hp: 1278, red: 0, green: 0, blue: 0},
      {name: '阿拉善盟', hp: 419, red: 0, green: 1, blue: 3}
    ];

    const 辽宁省 = [
      {name: '沈阳市', hp: 9100, red: 2, green: 0, blue: 0, yellow: 1},
      {name: '大连市', hp: 10002, red: 1, green: 1, blue: 1, yellow: 2},
      {name: '鞍山市', hp: 2180, red: 0, green: 0, blue: 2},
      {name: '抚顺市', hp: 1004, red: 0, green: 0, blue: 0},
      {name: '本溪市', hp: 1006, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '丹东市', hp: 1019, red: 0, green: 1, blue: 0, yellow: 1},
      {name: '锦州市', hp: 1365, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '营口市', hp: 1570, red: 0, green: 0, blue: 0},
      {name: '阜新市', hp: 652, red: 0, green: 0, blue: 1},
      {name: '辽阳市', hp: 1001, red: 0, green: 0, blue: 0},
      {name: '盘锦市', hp: 1418, red: 0, green: 1, blue: 0},
      {name: '铁岭市', hp: 789, red: 0, green: 0, blue: 0},
      {name: '朝阳市', hp: 1157, red: 0, green: 0, blue: 0},
      {name: '葫芦岛市', hp: 1014, red: 0, green: 0, blue: 0}
    ];

    const 吉林省 = [
      {name: '长春市', hp: 8006, red: 2, green: 1, blue: 3},
      {name: '吉林市', hp: 1702, red: 0, green: 1, blue: 0},
      {name: '四平市', hp: 602, red: 2, green: 0, blue: 0},
      {name: '辽源市', hp: 547, red: 0, green: 0, blue: 0},
      {name: '通化市', hp: 786, red: 0, green: 0, blue: 0},
      {name: '白山市', hp: 590, red: 0, green: 0, blue: 0},
      {name: '白城市', hp: 627, red: 0, green: 0, blue: 0},
      {name: '延边州', hp: 1018, red: 0, green: 3, blue: 0, yellow: 2},
      {name: '松原市', hp: 1031, red: 0, green: 1, blue: 0}
    ];

    const 黑龙江省 = [
      {name: '哈尔滨市', hp: 6189, red: 2, green: 2, blue: 2, yellow: 3},
      {name: '齐齐哈尔市', hp: 1402, red: 0, green: 1, blue: 0},
      {name: '牡丹江市', hp: 1095, red: 0, green: 2, blue: 0},
      {name: '佳木斯市', hp: 1052, red: 0, green: 0, blue: 2},
      {name: '大庆市', hp: 2693, red: 3, green: 0, blue: 0},
      {name: '伊春市', hp: 381, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '鸡西市', hp: 649, red: 0, green: 0, blue: 0, yellow: 2},
      {name: '鹤岗市', hp: 392, red: 0, green: 0, blue: 0},
      {name: '双鸭山市', hp: 571, red: 0, green: 0, blue: 0},
      {name: '七台河市', hp: 249, red: 0, green: 0, blue: 0},
      {name: '绥化市', hp: 1285, red: 0, green: 0, blue: 0},
      {name: '黑河市', hp: 742, red: 0, green: 2, blue: 0},
      {name: '大兴安岭地区', hp: 178, red: 3, green: 0, blue: 2}
    ];

    const 江苏省 = [
      {name: '南京市', hp: 19429, red: 3, green: 2, blue: 3, yellow: 2},
      {name: '无锡市', hp: 16774, red: 2, green: 1, blue: 0, yellow: 2},
      {name: '徐州市', hp: 9957, red: 0, green: 1, blue: 1, yellow: 1},
      {name: '常州市', hp: 11159, red: 2, green: 1, blue: 0},
      {name: '苏州市', hp: 27695, red: 3, green: 1, blue: 2, yellow: 2},
      {name: '南通市', hp: 12802, red: 0, green: 1, blue: 1},
      {name: '连云港市', hp: 4831, red: 0, green: 2, blue: 0},
      {name: '淮安市', hp: 5630, red: 2, green: 0, blue: 0, yellow: 1},
      {name: '盐城市', hp: 8045, red: 0, green: 1, blue: 0},
      {name: '扬州市', hp: 8057, red: 0, green: 1, blue: 2, yellow: 2},
      {name: '镇江市', hp: 5737, red: 0, green: 1, blue: 0, yellow: 2},
      {name: '泰州市', hp: 7255, red: 0, green: 0, blue: 0},
      {name: '宿迁市', hp: 5027, red: 0, green: 1, blue: 0}
    ];

    const 浙江省 = [
      {name: '杭州市', hp: 23011, red: 0, green: 3, blue: 0, yellow: 2},
      {name: '宁波市', hp: 18716, red: 1, green: 1, blue: 0},
      {name: '温州市', hp: 10214, red: 0, green: 1, blue: 1},
      {name: '绍兴市', hp: 8932, red: 2, green: 0, blue: 0, yellow: 2},
      {name: '湖州市', hp: 4453, red: 0, green: 1, blue: 0},
      {name: '嘉兴市', hp: 7851, red: 3, green: 2, blue: 0, yellow: 1},
      {name: '金华市', hp: 7313, red: 3, green: 1, blue: 0, yellow: 1},
      {name: '衢州市', hp: 2402, red: 1, green: 0, blue: 0, yellow: 1},
      {name: '台州市', hp: 7006, red: 0, green: 1, blue: 0},
      {name: '丽水市', hp: 2301, red: 0, green: 1, blue: 0},
      {name: '舟山市', hp: 2346, red: 0, green: 1, blue: 2}
    ];

    const 安徽省 = [
      {name: '合肥市', hp: 14210, red: 0, green: 0, blue: 0},
      {name: '芜湖市', hp: 5403, red: 0, green: 0, blue: 0},
      {name: '蚌埠市', hp: 2421, red: 0, green: 0, blue: 0},
      {name: '淮南市', hp: 1750, red: 0, green: 0, blue: 1, yellow: 2},
      {name: '马鞍山市', hp: 2921, red: 0, green: 0, blue: 0},
      {name: '淮北市', hp: 1419, red: 0, green: 0, blue: 0},
      {name: '铜陵市', hp: 1415, red: 0, green: 0, blue: 0},
      {name: '安庆市', hp: 3306, red: 0, green: 1, blue: 0},
      {name: '黄山市', hp: 1205, red: 1, green: 3, blue: 0},
      {name: '阜阳市', hp: 3778, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '宿州市', hp: 2538, red: 0, green: 0, blue: 0},
      {name: '滁州市', hp: 4034, red: 0, green: 2, blue: 0},
      {name: '六安市', hp: 2407, red: 0, green: 2, blue: 0},
      {name: '宣城市', hp: 2149, red: 2, green: 0, blue: 0},
      {name: '池州市', hp: 1225, red: 0, green: 2, blue: 0},
      {name: '亳州市', hp: 2621, red: 0, green: 0, blue: 1}
    ];

    const 江西省 = [
      {name: '南昌市', hp: 8142, red: 2, green: 0, blue: 1},
      {name: '赣州市', hp: 5221, red: 0, green: 1, blue: 0, yellow: 2},
      {name: '宜春市', hp: 3930, red: 0, green: 0, blue: 0, yellow: 2},
      {name: '吉安市', hp: 3106, red: 2, green: 0, blue: 0},
      {name: '上饶市', hp: 3936, red: 1, green: 0, blue: 1},
      {name: '抚州市', hp: 2298, red: 0, green: 1, blue: 3},
      {name: '九江市', hp: 4247, red: 0, green: 1, blue: 0},
      {name: '景德镇市', hp: 1190, red: 3, green: 0, blue: 0},
      {name: '萍乡市', hp: 1276, red: 0, green: 1, blue: 0},
      {name: '新余市', hp: 1216, red: 0, green: 0, blue: 0},
      {name: '鹰潭市', hp: 1459, red: 0, green: 1, blue: 0}
    ];

    const 福建省 = [
      {name: '福州市', hp: 15112, red: 0, green: 1, blue: 1},
      {name: '莆田市', hp: 3580, red: 0, green: 0, blue: 1},
      {name: '泉州市', hp: 13778, red: 0, green: 1, blue: 1},
      {name: '厦门市', hp: 8980, red: 1, green: 0, blue: 1},
      {name: '漳州市', hp: 6154, red: 0, green: 0, blue: 1},
      {name: '龙岩市', hp: 3579, red: 0, green: 2, blue: 1},
      {name: '三明市', hp: 2512, red: 0, green: 1, blue: 2},
      {name: '南平市', hp: 2190, red: 0, green: 2, blue: 0},
      {name: '宁德市', hp: 4252, red: 0, green: 1, blue: 1}
    ];

    const 山东省 = [
      {name: '济南市', hp: 14210, red: 1, green: 0, blue: 1, yellow: 1},
      {name: '青岛市', hp: 17561, red: 3, green: 1, blue: 1},
      {name: '淄博市', hp: 5089, red: 2, green: 1, blue: 0},
      {name: '枣庄市', hp: 2503, red: 1, green: 0, blue: 1},
      {name: '东营市', hp: 4503, red: 1, green: 0, blue: 1},
      {name: '烟台市', hp: 11351, red: 0, green: 0, blue: 2, yellow: 1},
      {name: '潍坊市', hp: 8587, red: 2, green: 1, blue: 0},
      {name: '济宁市', hp: 6128, red: 3, green: 0, blue: 0},
      {name: '泰安市', hp: 3804, red: 3, green: 0, blue: 0, yellow: 1},
      {name: '威海市', hp: 3896, red: 1, green: 0, blue: 1},
      {name: '日照市', hp: 2690, red: 0, green: 0, blue: 1},
      {name: '滨州市', hp: 3558, red: 0, green: 0, blue: 1},
      {name: '德州市', hp: 4215, red: 0, green: 0, blue: 2},
      {name: '聊城市', hp: 3304, red: 0, green: 0, blue: 0, yellow: 3},
      {name: '临沂市', hp: 6862, red: 0, green: 1, blue: 1},
      {name: '菏泽市', hp: 4937, red: 2, green: 0, blue: 0}
    ];

    const 河南省 = [
      {name: '郑州市', hp: 15245, red: 1, green: 2, blue: 1},
      {name: '开封市', hp: 2860, red: 2, green: 0, blue: 0},
      {name: '洛阳市', hp: 6165, red: 2, green: 1, blue: 0, yellow: 1},
      {name: '平顶山市', hp: 2929, red: 0, green: 1, blue: 0},
      {name: '安阳市', hp: 2766, red: 2, green: 0, blue: 0},
      {name: '鹤壁市', hp: 1144, red: 0, green: 0, blue: 0},
      {name: '新乡市', hp: 3687, red: 0, green: 0, blue: 0},
      {name: '焦作市', hp: 2480, red: 0, green: 1, blue: 0},
      {name: '濮阳市', hp: 2106, red: 0, green: 0, blue: 0},
      {name: '许昌市', hp: 3583, red: 1, green: 0, blue: 0},
      {name: '漯河市', hp: 1954, red: 0, green: 0, blue: 0},
      {name: '三门峡市', hp: 1703, red: 0, green: 1, blue: 0},
      {name: '商丘市', hp: 3475, red: 0, green: 1, blue: 0},
      {name: '周口市', hp: 3811, red: 0, green: 0, blue: 0},
      {name: '驻马店市', hp: 3502, red: 0, green: 0, blue: 0},
      {name: '南阳市', hp: 5168, red: 2, green: 0, blue: 0},
      {name: '信阳市', hp: 3197, red: 0, green: 1, blue: 0, yellow: 2},
      {name: '济源市', hp: 808, red: 0, green: 1, blue: 0}
    ];

    const 湖北省 = [
      {name: '武汉市', hp: 22147, red: 0, green: 2, blue: 1},
      {name: '黄石市', hp: 2430, red: 0, green: 0, blue: 0},
      {name: '十堰市', hp: 2705, red: 0, green: 1, blue: 0},
      {name: '荆州市', hp: 3712, red: 1, green: 0, blue: 0},
      {name: '宜昌市', hp: 6464, red: 0, green: 2, blue: 0},
      {name: '襄阳市', hp: 6114, red: 1, green: 0, blue: 0},
      {name: '鄂州市', hp: 1416, red: 0, green: 0, blue: 0},
      {name: '荆门市', hp: 2602, red: 0, green: 0, blue: 0},
      {name: '黄冈市', hp: 3304, red: 0, green: 0, blue: 0},
      {name: '孝感市', hp: 3399, red: 0, green: 1, blue: 0},
      {name: '咸宁市', hp: 2033, red: 1, green: 0, blue: 0},
      {name: '仙桃市', hp: 1191, red: 0, green: 0, blue: 0},
      {name: '潜江市', hp: 1015, red: 0, green: 0, blue: 1},
      {name: '神农架林区', hp: 52, red: 0, green: 1, blue: 0},
      {name: '恩施州', hp: 1742, red: 1, green: 0, blue: 0},
      {name: '天门市', hp: 832, red: 0, green: 1, blue: 0, yellow: 1},
      {name: '随州市', hp: 1503, red: 1, green: 0, blue: 0}
    ];

    const 湖南省 = [
      {name: '长沙市', hp: 15738, red: 1, green: 1, blue: 1},
      {name: '株洲市', hp: 4063, red: 1, green: 0, blue: 1},
      {name: '湘潭市', hp: 3077, red: 0, green: 1, blue: 0},
      {name: '衡阳市', hp: 4690, red: 0, green: 2, blue: 0},
      {name: '邵阳市', hp: 2883, red: 0, green: 0, blue: 0},
      {name: '岳阳市', hp: 5387, red: 0, green: 2, blue: 0},
      {name: '张家界市', hp: 668, red: 1, green: 0, blue: 0},
      {name: '益阳市', hp: 2381, red: 0, green: 0, blue: 0},
      {name: '常德市', hp: 4771, red: 1, green: 0, blue: 0},
      {name: '娄底市', hp: 2237, red: 0, green: 0, blue: 0},
      {name: '郴州市', hp: 3502, red: 1, green: 0, blue: 0},
      {name: '永州市', hp: 2830, red: 0, green: 2, blue: 0},
      {name: '怀化市', hp: 2192, red: 0, green: 0, blue: 0},
      {name: '湘西州', hp: 890, red: 1, green: 1, blue: 0}
    ];

    const 广东省 = [
      {name: '广州市', hp: 32039, red: 0, green: 1, blue: 1},
      {name: '深圳市', hp: 38732, red: 1, green: 0, blue: 1},
      {name: '珠海市', hp: 4573, red: 0, green: 2, blue: 1},
      {name: '汕头市', hp: 3024, red: 0, green: 0, blue: 1},
      {name: '佛山市', hp: 13157, red: 2, green: 1, blue: 2},
      {name: '韶关市', hp: 1705, red: 0, green: 1, blue: 0},
      {name: '湛江市', hp: 3953, red: 1, green: 0, blue: 1, yellow: 1},
      {name: '肇庆市', hp: 2975, red: 1, green: 1, blue: 0},
      {name: '江门市', hp: 4294, red: 0, green: 1, blue: 1},
      {name: '茂名市', hp: 4106, red: 0, green: 0, blue: 1},
      {name: '惠州市', hp: 6364, red: 1, green: 1, blue: 1},
      {name: '梅州市', hp: 1583, red: 1, green: 0, blue: 0},
      {name: '汕尾市', hp: 1546, red: 0, green: 0, blue: 1},
      {name: '河源市', hp: 1435, red: 1, green: 0, blue: 0},
      {name: '阳江市', hp: 1671, red: 0, green: 0, blue: 1},
      {name: '清远市', hp: 2317, red: 0, green: 1, blue: 0},
      {name: '东莞市', hp: 12760, red: 0, green: 0, blue: 1},
      {name: '中山市', hp: 4261, red: 1, green: 0, blue: 1},
      {name: '潮州市', hp: 1452, red: 0, green: 0, blue: 1},
      {name: '揭阳市', hp: 2554, red: 0, green: 0, blue: 1},
      {name: '云浮市', hp: 1345, red: 0, green: 0, blue: 0}
    ];

    const 广西壮族自治区 = [
      {name: '南宁市', hp: 6212, red: 0, green: 1, blue: 1},
      {name: '柳州市', hp: 3097, red: 0, green: 1, blue: 1},
      {name: '桂林市', hp: 2580, red: 0, green: 0, blue: 1, yellow: 3},
      {name: '梧州市', hp: 1720, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '北海市', hp: 1974, red: 1, green: 0, blue: 1},
      {name: '崇左市', hp: 1359, red: 1, green: 1, blue: 0},
      {name: '来宾市', hp: 1050, red: 0, green: 0, blue: 0},
      {name: '贵港市', hp: 1628, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '贺州市', hp: 1007, red: 0, green: 1, blue: 0},
      {name: '玉林市', hp: 2437, red: 0, green: 0, blue: 1},
      {name: '百色市', hp: 2101, red: 1, green: 0, blue: 0},
      {name: '河池市', hp: 1454, red: 0, green: 0, blue: 0},
      {name: '钦州市', hp: 1908, red: 0, green: 0, blue: 1},
      {name: '防城港市', hp: 1201, red: 0, green: 0, blue: 1}
    ];

    const 海南省 = [
      {name: '海口市', hp: 2563, red: 0, green: 0, blue: 1},
      {name: '三亚市', hp: 1034, red: 2, green: 0, blue: 1},
      {name: '三沙市', hp: 8, red: 1, green: 3, blue: 2},
      {name: '琼海市', hp: 387, red: 0, green: 0, blue: 1},
      {name: '文昌市', hp: 376, red: 1, green: 0, blue: 2, yellow: 2},
      {name: '万宁市', hp: 353, red: 0, green: 0, blue: 1},
      {name: '定安县', hp: 140, red: 0, green: 0, blue: 0},
      {name: '屯昌县', hp: 116, red: 0, green: 0, blue: 0},
      {name: '澄迈县', hp: 560, red: 0, green: 0, blue: 1},
      {name: '临高县', hp: 268, red: 0, green: 0, blue: 1},
      {name: '五指山市', hp: 52, red: 0, green: 1, blue: 0},
      {name: '东方市', hp: 285, red: 0, green: 0, blue: 1},
      {name: '白沙县', hp: 72, red: 0, green: 0, blue: 0},
      {name: '昌江县', hp: 166, red: 0, green: 0, blue: 1},
      {name: '乐东县', hp: 234, red: 0, green: 0, blue: 1},
      {name: '陵水县', hp: 288, red: 0, green: 0, blue: 1},
      {name: '保亭县', hp: 89, red: 1, green: 0, blue: 0},
      {name: '琼中县', hp: 89, red: 0, green: 0, blue: 0},
      {name: '儋州市', hp: 1030, red: 0, green: 0, blue: 1}
    ];

    const 四川省 = [
      {name: '成都市', hp: 24764, red: 2, green: 2, blue: 1},
      {name: '绵阳市', hp: 4601, red: 0, green: 1, blue: 0},
      {name: '自贡市', hp: 2003, red: 1, green: 0, blue: 0},
      {name: '攀枝花市', hp: 1410, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '泸州市', hp: 3004, red: 1, green: 0, blue: 0},
      {name: '德阳市', hp: 3387, red: 1, green: 0, blue: 0},
      {name: '广元市', hp: 1349, red: 0, green: 1, blue: 0},
      {name: '遂宁市', hp: 2002, red: 0, green: 0, blue: 0},
      {name: '内江市', hp: 2051, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '乐山市', hp: 2502, red: 2, green: 1, blue: 0},
      {name: '资阳市', hp: 1151, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '宜宾市', hp: 4135, red: 1, green: 0, blue: 0},
      {name: '南充市', hp: 2902, red: 0, green: 1, blue: 0},
      {name: '达州市', hp: 2991, red: 0, green: 0, blue: 0},
      {name: '雅安市', hp: 1132, red: 0, green: 1, blue: 0, yellow: 3},
      {name: '阿坝州', hp: 601, red: 2, green: 0, blue: 0},
      {name: '甘孜州', hp: 613, red: 2, green: 1, blue: 0},
      {name: '凉山州', hp: 2606, red: 2, green: 0, blue: 0},
      {name: '广安市', hp: 1701, red: 0, green: 0, blue: 0},
      {name: '巴中市', hp: 917, red: 0, green: 1, blue: 0},
      {name: '眉山市', hp: 2009, red: 1, green: 0, blue: 0}
    ];

    const 贵州省 = [
      {name: '贵阳市', hp: 6038, red: 0, green: 1, blue: 0},
      {name: '六盘水市', hp: 1778, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '遵义市', hp: 5206, red: 3, green: 0, blue: 0},
      {name: '铜仁市', hp: 1723, red: 0, green: 1, blue: 0},
      {name: '黔西南州', hp: 1535, red: 0, green: 1, blue: 0},
      {name: '毕节市', hp: 2541, red: 1, green: 0, blue: 0, yellow: 1},
      {name: '安顺市', hp: 1232, red: 2, green: 0, blue: 0},
      {name: '黔东南州', hp: 1500, red: 0, green: 1, blue: 0},
      {name: '黔南州', hp: 2008, red: 1, green: 2, blue: 0}
    ];

    const 云南省 = [
      {name: '昆明市', hp: 8637, red: 0, green: 1, blue: 1},
      {name: '昭通市', hp: 2103, red: 0, green: 0, blue: 0, yellow: 1}, 
      {name: '曲靖市', hp: 3778, red: 0, green: 0, blue: 1},
      {name: '楚雄州', hp: 2040, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '玉溪市', hp: 2688, red: 0, green: 1, blue: 0},
      {name: '红河州', hp: 3155, red: 0, green: 0, blue: 1},
      {name: '文山州', hp: 1633, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '普洱市', hp: 1252, red: 0, green: 0, blue: 0, yellow: 2},
      {name: '西双版纳州', hp: 941, red: 1, green: 0, blue: 0},
      {name: '大理州', hp: 2088, red: 0, green: 1, blue: 1, yellow: 1},
      {name: '保山市', hp: 1347, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '德宏州', hp: 648, red: 0, green: 0, blue: 0},
      {name: '丽江市', hp: 744, red: 0, green: 2, blue: 0},
      {name: '怒江州', hp: 289, red: 1, green: 0, blue: 0},
      {name: '迪庆州', hp: 317, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '临沧市', hp: 1128, red: 1, green: 0, blue: 0}
    ];

    const 西藏自治区 = [
      {name: '拉萨市', hp: 1091, red: 0, green: 3, blue: 0},
      {name: '昌都市', hp: 425, red: 1, green: 0, blue: 0},
      {name: '山南市', hp: 332, red: 0, green: 0, blue: 0},
      {name: '日喀则市', hp: 510, red: 0, green: 3, blue: 0},
      {name: '那曲市', hp: 268, red: 0, green: 0, blue: 0},
      {name: '阿里地区', hp: 114, red: 0, green: 0, blue: 0},
      {name: '林芝市', hp: 292, red: 0, green: 2, blue: 0}
    ];

    const 陕西省 = [
      {name: '西安市', hp: 13903, red: 3, green: 2, blue: 0},
      {name: '铜川市', hp: 607, red: 0, green: 0, blue: 0},
      {name: '宝鸡市', hp: 2649, red: 0, green: 1, blue: 0},
      {name: '咸阳市', hp: 3270, red: 1, green: 0, blue: 0},
      {name: '渭南市', hp: 2232, red: 0, green: 2, blue: 0},
      {name: '汉中市', hp: 2004, red: 0, green: 0, blue: 0},
      {name: '安康市', hp: 1190, red: 0, green: 0, blue: 1},
      {name: '商洛市', hp: 824, red: 0, green: 1, blue: 0},
      {name: '延安市', hp: 2372, red: 3, green: 0, blue: 0},
      {name: '榆林市', hp: 7501, red: 0, green: 0, blue: 1}
    ];

    const 甘肃省 = [
      {name: '兰州市', hp: 3904, red: 0, green: 0, blue: 2},
      {name: '嘉峪关市', hp: 391, red: 0, green: 2, blue: 0},
      {name: '金昌市', hp: 670, red: 0, green: 1, blue: 0},
      {name: '白银市', hp: 789, red: 0, green: 0, blue: 0},
      {name: '天水市', hp: 981, red: 0, green: 1, blue: 1},
      {name: '酒泉市', hp: 1104, red: 1, green: 3, blue: 0},
      {name: '张掖市', hp: 734, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '武威市', hp: 802, red: 0, green: 1, blue: 0},
      {name: '定西市', hp: 794, red: 1, green: 0, blue: 0},
      {name: '陇南市', hp: 716, red: 0, green: 0, blue: 0},
      {name: '平凉市', hp: 755, red: 0, green: 1, blue: 0},
      {name: '庆阳市', hp: 1235, red: 0, green: 0, blue: 0},
      {name: '临夏州', hp: 547, red: 0, green: 0, blue: 0},
      {name: '甘南州', hp: 276, red: 0, green: 1, blue: 0}
    ];

    const 宁夏回族自治区 = [
      {name: '银川市', hp: 3034, red: 1, green: 1, blue: 0},
      {name: '石嘴山市', hp: 580, red: 1, green: 0, blue: 1},
      {name: '吴忠市', hp: 962, red: 1, green: 0, blue: 0},
      {name: '固原市', hp: 488, red: 0, green: 1, blue: 0},
      {name: '中卫市', hp: 633, red: 1, green: 0, blue: 0}
    ];

    const 青海省 = [
      {name: '西宁市', hp: 1915, red: 0, green: 1, blue: 0},
      {name: '海东市', hp: 616, red: 0, green: 0, blue: 1},
      {name: '海北州', hp: 123, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '黄南州', hp: 124, red: 0, green: 0, blue: 0},
      {name: '海南州', hp: 246, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '果洛州', hp: 73, red: 0, green: 0, blue: 0},
      {name: '玉树州', hp: 92, red: 0, green: 2, blue: 0},
      {name: '海西州', hp: 917, red: 0, green: 1, blue: 0, yellow: 1}
    ];

    const 新疆维吾尔自治区 = [
      {name: '乌鲁木齐市', hp: 4658, red: 1, green: 0, blue: 1},
      {name: '昌吉州', hp: 2638, red: 0, green: 0, blue: 0},
      {name: '石河子市', hp: 532, red: 1, green: 0, blue: 0},
      {name: '博尔塔拉州', hp: 575, red: 2, green: 0, blue: 0},
      {name: '伊犁州', hp: 1936, red: 0, green: 0, blue: 0},
      {name: '塔城地区', hp: 1050, red: 0, green: 0, blue: 0},
      {name: '阿勒泰地区', hp: 484, red: 1, green: 0, blue: 0},
      {name: '克拉玛依市', hp: 1304, red: 1, green: 0, blue: 0},
      {name: '吐鲁番市', hp: 668, red: 0, green: 1, blue: 0, yellow: 1},
      {name: '哈密市', hp: 1163, red: 0, green: 0, blue: 0, yellow: 3},
      {name: '巴音郭楞州', hp: 1724, red: 1, green: 1, blue: 0, yellow: 1},
      {name: '阿克苏地区', hp: 2043, red: 0, green: 0, blue: 0, yellow: 1},
      {name: '克孜勒苏州', hp: 272, red: 1, green: 0, blue: 0},
      {name: '喀什地区', hp: 1752, red: 0, green: 1, blue: 0},
      {name: '和田地区', hp: 648, red: 2, green: 0, blue: 1}
    ];

    const 台湾省 = [
      {name: '台北市', hp: 11336, red: 2, green: 1, blue: 0},
      {name: '桃园市', hp: 6203, red: 0, green: 0, blue: 1},
      {name: '嘉义市', hp: 716, red: 0, green: 0, blue: 0},
      {name: '新北市', hp: 11119, red: 0, green: 0, blue: 1},
      {name: '基隆市', hp: 983, red: 0, green: 0, blue: 1},
      {name: '台南市', hp: 4566, red: 0, green: 0, blue: 1},
      {name: '台中市', hp: 7695, red: 1, green: 0, blue: 1},
      {name: '新竹市', hp: 1444, red: 0, green: 0, blue: 1},
      {name: '高雄市', hp: 7155, red: 0, green: 0, blue: 1},
      {name: '南投县', hp: 1061, red: 1, green: 0, blue: 0},
      {name: '彰化县', hp: 2971, red: 0, green: 1, blue: 1},
      {name: '新竹县', hp: 1541, red: 0, green: 0, blue: 1},
      {name: '澎湖县', hp: 282, red: 1, green: 0, blue: 2},
      {name: '台东县', hp: 510, red: 0, green: 0, blue: 1},
      {name: '宜兰县', hp: 1199, red: 0, green: 0, blue: 1},
      {name: '屏东县', hp: 1829, red: 0, green: 1, blue: 1},
      {name: '嘉义县', hp: 1068, red: 0, green: 1, blue: 1},
      {name: '云林县', hp: 1561, red: 0, green: 0, blue: 1},
      {name: '花莲县', hp: 853, red: 0, green: 0, blue: 1},
      {name: '苗栗县', hp: 1352, red: 0, green: 0, blue: 1}
    ];

    // 合并所有城市数据为一个大池
    const ALL_CITIES = [
      ...直辖市和特区, ...河北省, ...山西省, ...内蒙古自治区,
      ...辽宁省, ...吉林省, ...黑龙江省, ...江苏省, ...浙江省,
      ...安徽省, ...福建省, ...江西省, ...山东省, ...河南省,
      ...湖北省, ...湖南省, ...广东省, ...广西壮族自治区, ...海南省,
      ...四川省, ...贵州省, ...云南省, ...西藏自治区, ...陕西省,
      ...甘肃省, ...青海省, ...宁夏回族自治区, ...新疆维吾尔自治区, ...台湾省
    ];

    // 省份映射：城市名 -> 省份数组
    const PROVINCE_MAP = {};
    const PROVINCES = [
      { name: '直辖市和特区', cities: 直辖市和特区 },
      { name: '河北省', cities: 河北省 },
      { name: '山西省', cities: 山西省 },
      { name: '内蒙古自治区', cities: 内蒙古自治区 },
      { name: '辽宁省', cities: 辽宁省 },
      { name: '吉林省', cities: 吉林省 },
      { name: '黑龙江省', cities: 黑龙江省 },
      { name: '江苏省', cities: 江苏省 },
      { name: '浙江省', cities: 浙江省 },
      { name: '安徽省', cities: 安徽省 },
      { name: '福建省', cities: 福建省 },
      { name: '江西省', cities: 江西省 },
      { name: '山东省', cities: 山东省 },
      { name: '河南省', cities: 河南省 },
      { name: '湖北省', cities: 湖北省 },
      { name: '湖南省', cities: 湖南省 },
      { name: '广东省', cities: 广东省 },
      { name: '广西壮族自治区', cities: 广西壮族自治区 },
      { name: '海南省', cities: 海南省 },
      { name: '四川省', cities: 四川省 },
      { name: '贵州省', cities: 贵州省 },
      { name: '云南省', cities: 云南省 },
      { name: '西藏自治区', cities: 西藏自治区 },
      { name: '陕西省', cities: 陕西省 },
      { name: '甘肃省', cities: 甘肃省 },
      { name: '青海省', cities: 青海省 },
      { name: '宁夏回族自治区', cities: 宁夏回族自治区 },
      { name: '新疆维吾尔自治区', cities: 新疆维吾尔自治区 },
      { name: '台湾省', cities: 台湾省 }
    ];
    // 建立映射
    for (const province of PROVINCES) {
      for (const city of province.cities) {
        PROVINCE_MAP[city.name] = province;
      }
    }
