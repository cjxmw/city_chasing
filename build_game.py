# -*- coding: utf-8 -*-
html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>地区追捕战 - 主持人控制台</title>
<style>
:root {
    --bg-primary: #0d1117;
    --bg-secondary: #161b22;
    --bg-tertiary: #21262d;
    --border-color: #30363d;
    --text-primary: #e6edf3;
    --text-secondary: #8b949e;
    --accent-blue: #58a6ff;
    --accent-green: #3fb950;
    --accent-red: #f85149;
    --accent-yellow: #d29922;
    --accent-purple: #a371f7;
    --accent-cyan: #56d4dd;
}
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    background-color: var(--bg-primary);
    color: var(--text-primary);
    min-height: 100vh;
    overflow-x: hidden;
}
.container { max-width: 1800px; margin: 0 auto; padding: 16px; }
.header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px 24px;
    background-color: var(--bg-secondary);
    border-radius: 12px;
    margin-bottom: 16px;
    border: 1px solid var(--border-color);
    flex-wrap: wrap;
    gap: 12px;
}
.header h1 {
    font-size: 22px;
    font-weight: 600;
    background: linear-gradient(90deg, var(--accent-blue), var(--accent-purple));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.game-controls { display: flex; gap: 8px; flex-wrap: wrap; }
.btn {
    padding: 8px 16px;
    border: none;
    border-radius: 6px;
    font-size: 14px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s ease;
}
.btn-primary { background-color: var(--accent-blue); color: white; }
.btn-secondary { background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color); }
.btn-success { background-color: var(--accent-green); color: white; }
.btn-danger { background-color: var(--accent-red); color: white; }
.btn-warning { background-color: var(--accent-yellow); color: var(--bg-primary); }
.btn-small { padding: 4px 8px; font-size: 12px; }
.btn:disabled { opacity: 0.5; cursor: not-allowed; }
.section {
    background-color: var(--bg-secondary);
    border-radius: 12px;
    border: 1px solid var(--border-color);
    padding: 16px;
    margin-bottom: 16px;
}
.section-title {
    font-size: 16px;
    font-weight: 600;
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border-color);
}
.game-settings { display: flex; gap: 24px; flex-wrap: wrap; align-items: center; }
.setting-item { display: flex; flex-direction: column; gap: 4px; }
.setting-item label { font-size: 14px; color: var(--text-secondary); }
.setting-item input, .setting-item select {
    padding: 8px 12px;
    background-color: var(--bg-tertiary);
    border: 1px solid var(--border-color);
    border-radius: 6px;
    color: var(--text-primary);
    font-size: 14px;
    min-width: 120px;
}
.players-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
    gap: 16px;
}
.player-card {
    background-color: var(--bg-tertiary);
    border-radius: 10px;
    padding: 16px;
    border: 1px solid var(--border-color);
}
.player-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
    gap: 8px;
}
.player-name-input {
    flex: 1;
    padding: 6px 10px;
    background-color: var(--bg-primary);
    border: 1px solid var(--border-color);
    border-radius: 4px;
    color: var(--accent-blue);
    font-size: 16px;
    font-weight: 600;
}
.status-badge {
    padding: 2px 8px;
    border-radius: 12px;
    font-size: 12px;
    font-weight: 500;
    white-space: nowrap;
}
.status-safe { background-color: rgba(63, 185, 80, 0.2); color: var(--accent-green); }
.status-caught { background-color: rgba(248, 81, 73, 0.2); color: var(--accent-red); }
.status-arrived { background-color: rgba(163, 113, 247, 0.2); color: var(--accent-purple); }
.status-frozen { background-color: rgba(86, 212, 221, 0.2); color: var(--accent-cyan); }
.player-info {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin-bottom: 12px;
}
.info-item { display: flex; flex-direction: column; gap: 2px; }
.info-item label { font-size: 12px; color: var(--text-secondary); }
.info-item input {
    padding: 6px 8px;
    background-color: var(--bg-primary);
    border: 1px solid var(--border-color);
    border-radius: 4px;
    color: var(--text-primary);
    font-size: 13px;
    width: 100%;
}
.cards-section { margin-top: 12px; }
.cards-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    flex-wrap: wrap;
    gap: 4px;
}
.cards-header span { font-size: 13px; color: var(--text-secondary); }
.card-buttons { display: flex; gap: 4px; flex-wrap: wrap; }
.cards-list {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    max-height: 120px;
    overflow-y: auto;
    min-height: 30px;
}
.card-item {
    padding: 4px 8px;
    background-color: var(--bg-primary);
    border: 1px solid var(--border-color);
    border-radius: 4px;
    font-size: 12px;
    cursor: pointer;
}
.card-item:hover { border-color: var(--accent-green); }
.hunter-panel {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
}
.hunter-info { display: flex; flex-direction: column; gap: 8px; }
.hunter-info label { font-size: 13px; color: var(--text-secondary); }
.hunter-info input {
    padding: 8px 12px;
    background-color: var(--bg-tertiary);
    border: 1px solid var(--border-color);
    border-radius: 6px;
    color: var(--text-primary);
    font-size: 14px;
}
.hunter-gold {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 18px;
    font-weight: 700;
    color: var(--accent-yellow);
}
.skills-section {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
}
.skill-panel {
    background-color: var(--bg-tertiary);
    border-radius: 10px;
    padding: 16px;
}
.skill-panel h3 {
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border-color);
}
.skill-selector { display: flex; flex-direction: column; gap: 8px; }
.skill-selector select {
    padding: 10px 12px;
    background-color: var(--bg-primary);
    border: 1px solid var(--border-color);
    border-radius: 6px;
    color: var(--text-primary);
    font-size: 14px;
    cursor: pointer;
}
.skill-info {
    padding: 12px;
    background-color: var(--bg-primary);
    border-radius: 6px;
    font-size: 13px;
    color: var(--text-secondary);
    line-height: 1.5;
    min-height: 60px;
}
.battle-log {
    max-height: 300px;
    overflow-y: auto;
    background-color: var(--bg-tertiary);
    border-radius: 8px;
    padding: 12px;
}
.log-item {
    padding: 8px 12px;
    margin-bottom: 4px;
    border-radius: 4px;
    font-size: 13px;
    display: flex;
    gap: 8px;
    align-items: flex-start;
}
.log-timestamp { color: var(--text-secondary); font-size: 11px; white-space: nowrap; }
.log-message { flex: 1; }
.log-skill { background-color: rgba(88, 166, 255, 0.1); border-left: 3px solid var(--accent-blue); }
.log-move { background-color: rgba(63, 185, 80, 0.1); border-left: 3px solid var(--accent-green); }
.log-arrival { background-color: rgba(163, 113, 247, 0.1); border-left: 3px solid var(--accent-purple); }
.log-caught { background-color: rgba(248, 81, 73, 0.1); border-left: 3px solid var(--accent-red); }
.log-quiz { background-color: rgba(210, 153, 34, 0.1); border-left: 3px solid var(--accent-yellow); }
.log-system { background-color: rgba(139, 148, 158, 0.1); border-left: 3px solid var(--text-secondary); }
.modal-overlay {
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background-color: rgba(0, 0, 0, 0.7);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1000;
    opacity: 0;
    visibility: hidden;
    z-index: 1000;
}
.modal-overlay.show { opacity: 1; visibility: visible; }
.modal {
    background-color: var(--bg-secondary);
    border-radius: 12px;
    border: 1px solid var(--border-color);
    padding: 24px;
    min-width: 400px;
    max-width: 90%;
    max-height: 90vh;
    overflow-y: auto;
}
.modal-title { font-size: 18px; font-weight: 600; margin-bottom: 16px; }
.modal-buttons { display: flex; gap: 12px; justify-content: flex-end; margin-top: 20px; }
.quiz-options { display: flex; flex-direction: column; gap: 12px; }
.quiz-option {
    padding: 12px 16px;
    background-color: var(--bg-tertiary);
    border: 1px solid var(--border-color);
    border-radius: 8px;
    cursor: pointer;
    font-size: 14px;
    text-align: center;
}
.quiz-option:hover { border-color: var(--accent-blue); }
.quiz-player-info {
    padding: 12px;
    background-color: var(--bg-tertiary);
    border-radius: 6px;
    margin-bottom: 16px;
    text-align: center;
    font-size: 14px;
}
.quiz-player-info strong { color: var(--accent-blue); font-size: 16px; }
.turn-indicator {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 8px 16px;
    background-color: rgba(88, 166, 255, 0.1);
    border-radius: 6px;
    margin-bottom: 12px;
}
.turn-indicator span { font-size: 14px; color: var(--accent-blue); font-weight: 600; }
.turn-number { font-size: 24px; font-weight: 700; color: var(--text-primary); }
.special-round {
    padding: 4px 8px;
    background-color: var(--accent-yellow);
    color: var(--bg-primary);
    border-radius: 4px;
    font-size: 12px;
    font-weight: 600;
}
.treasure-count { color: var(--accent-yellow); font-size: 12px; }
.progress-bar {
    height: 4px;
    background-color: var(--bg-primary);
    border-radius: 2px;
    overflow: hidden;
    margin-top: 4px;
}
.progress-fill { height: 100%; background-color: var(--accent-green); border-radius: 2px; }
.bomb-indicator {
    display: inline-block;
    padding: 2px 6px;
    background-color: rgba(248, 81, 73, 0.2);
    color: var(--accent-red);
    border-radius: 4px;
    font-size: 12px;
    margin-top: 4px;
}
.forbidden-cities {
    margin-top: 12px;
    padding: 8px;
    background-color: rgba(248, 81, 73, 0.1);
    border-radius: 4px;
}
.forbidden-cities h4 { font-size: 12px; color: var(--accent-red); margin-bottom: 4px; }
.forbidden-city-tag {
    display: inline-block;
    padding: 2px 6px;
    background-color: var(--accent-red);
    color: white;
    border-radius: 2px;
    font-size: 11px;
    margin-right: 4px;
    margin-bottom: 4px;
}
.search-input {
    padding: 8px 12px;
    background-color: var(--bg-primary);
    border: 1px solid var(--border-color);
    border-radius: 4px;
    color: var(--text-primary);
    font-size: 13px;
    width: 100%;
    margin-bottom: 8px;
}
.save-slots {
    display: flex;
    flex-direction: column;
    gap: 8px;
    max-height: 300px;
    overflow-y: auto;
}
.save-slot {
    padding: 12px;
    background-color: var(--bg-tertiary);
    border: 1px solid var(--border-color);
    border-radius: 8px;
    cursor: pointer;
}
.save-slot:hover { border-color: var(--accent-blue); }
.save-info { display: flex; justify-content: space-between; align-items: center; }
.save-name { font-size: 14px; font-weight: 500; }
.save-date { font-size: 12px; color: var(--text-secondary); }
.save-meta { margin-top: 4px; font-size: 12px; color: var(--text-secondary); }
@media (max-width: 768px) {
    .header { flex-direction: column; text-align: center; }
    .game-controls { justify-content: center; }
    .skills-section { grid-template-columns: 1fr; }
    .players-grid { grid-template-columns: 1fr; }
    .player-info { grid-template-columns: 1fr; }
    .modal { min-width: 90%; padding: 16px; }
}
</style>
</head>
<body>
<div class="container">
    <div class="header">
        <h1>地区追捕战 - 主持人控制台</h1>
        <div class="game-controls">
            <button class="btn btn-primary" id="btnNextTurn">下一回合</button>
            <button class="btn btn-secondary" id="btnShowQuiz">答题</button>
            <button class="btn btn-warning" id="btnReset">重置数据</button>
            <button class="btn btn-secondary" id="btnSave">保存存档</button>
            <button class="btn btn-secondary" id="btnLoad">读取存档</button>
            <button class="btn btn-secondary" id="btnUndo">撤销上轮</button>
            <button class="btn btn-secondary" id="btnRedo">读取下轮</button>
        </div>
    </div>
    <div class="turn-indicator">
        <span>当前回合:</span>
        <span class="turn-number" id="currentTurn">1</span>
        <span>/</span>
        <span id="maxTurns">20</span>
        <span id="roundType"></span>
    </div>
    <div class="section">
        <div class="section-title">游戏设置</div>
        <div class="game-settings">
            <div class="setting-item">
                <label>总人数 (3-6人)</label>
                <input type="number" id="totalPlayers" value="4" min="3" max="6">
            </div>
            <div class="setting-item">
                <label>总轮数</label>
                <input type="number" id="maxRounds" value="20" min="10" max="50">
            </div>
            <div class="setting-item">
                <label>终点大区</label>
                <select id="endRegion">
                    <option value="华东">华东地区</option>
                    <option value="华北">华北地区</option>
                    <option value="华南">华南地区</option>
                    <option value="华中">华中地区</option>
                    <option value="西南">西南地区</option>
                    <option value="西北">西北地区</option>
                    <option value="东北">东北地区</option>
                </select>
            </div>
        </div>
    </div>
    <div class="section">
        <div class="section-title">玩家信息</div>
        <div class="players-grid" id="playersGrid"></div>
    </div>
    <div class="section">
        <div class="section-title">抓捕者信息</div>
        <div class="hunter-panel">
            <div class="hunter-info">
                <label>抓捕者名称</label>
                <input type="text" id="hunterName" value="抓捕者">
            </div>
            <div class="hunter-info">
                <label>起点位置</label>
                <input type="text" id="hunterStart" readonly>
            </div>
            <div class="hunter-info">
                <label>当前位置</label>
                <input type="text" id="hunterLocation" readonly>
            </div>
            <div class="hunter-gold">
                <span>💰</span>
                <span id="hunterGold">0</span>
                <span>金币</span>
            </div>
        </div>
        <div class="forbidden-cities" id="forbiddenCities">
            <h4>禁区</h4>
            <div id="forbiddenCityTags">暂无禁区</div>
        </div>
    </div>
    <div class="section">
        <div class="section-title">技能列表</div>
        <div class="skills-section">
            <div class="skill-panel">
                <h3>玩家技能卡</h3>
                <div class="skill-selector">
                    <select id="playerUserSelect"><option value="">选择使用者</option></select>
                    <div class="skill-info" id="playerCardsDisplay">请先选择使用者</div>
                    <select id="playerSkillSelect">
                        <option value="">选择技能卡</option>
                        <option value="1">乘船卡</option>
                        <option value="2">撤退卡</option>
                        <option value="3">透视卡</option>
                        <option value="4">互通卡</option>
                        <option value="5">双倍卡</option>
                        <option value="6">传送卡</option>
                        <option value="7">清除卡</option>
                    </select>
                    <div class="skill-info" id="playerSkillInfo">请选择技能卡查看详情</div>
                    <select id="playerTargetSelect"><option value="">选择目标玩家</option></select>
                    <button class="btn btn-success" id="btnUsePlayerSkill">使用技能</button>
                </div>
            </div>
            <div class="skill-panel">
                <h3>抓捕者金币技能</h3>
                <div class="skill-selector">
                    <select id="hunterSkillSelect">
                        <option value="">选择技能</option>
                        <option value="1">先声夺人 (1金币)</option>
                        <option value="2">定海神针 (1金币)</option>
                        <option value="3">金币贷款 (1金币)</option>
                        <option value="4">拔旗易帜 (3金币)</option>
                        <option value="5">城市试炼 (4金币)</option>
                        <option value="6">苟延残喘 (5金币)</option>
                        <option value="7">抛砖引玉 (6金币)</option>
                        <option value="8">焕然一新 (7金币)</option>
                        <option value="9">金融海啸 (8金币)</option>
                        <option value="10">人质交换 (8金币)</option>
                        <option value="11">借尸还魂 (10金币)</option>
                        <option value="12">惊天动地 (12金币)</option>
                    </select>
                    <div class="skill-info" id="hunterSkillInfo">请选择技能查看详情</div>
                    <select id="hunterTargetSelect"><option value="">选择目标玩家</option></select>
                    <button class="btn btn-danger" id="btnUseHunterSkill">施放技能</button>
                </div>
            </div>
        </div>
    </div>
    <div class="section">
        <div class="section-title">战斗日志</div>
        <div class="battle-log" id="battleLog"></div>
    </div>
</div>
<div class="modal-overlay" id="quizModal">
    <div class="modal">
        <div class="modal-title">答题环节</div>
        <div class="quiz-player-info" id="quizPlayerInfo">第 <span id="quizRound">3</span> 回合答题</div>
        <div class="quiz-options">
            <div class="quiz-option" id="quizCorrect">答对 ✓</div>
            <div class="quiz-option" id="quizWrong">答错 ✗</div>
            <div class="quiz-option" id="quizSkip">跳过此玩家</div>
        </div>
    </div>
</div>
<div class="modal-overlay" id="saveModal">
    <div class="modal">
        <div class="modal-title">保存存档</div>
        <input type="text" id="saveName" placeholder="输入存档名称" class="search-input">
        <div class="save-slots" id="saveSlots"></div>
        <div class="modal-buttons">
            <button class="btn btn-secondary" id="btnCloseSave">取消</button>
            <button class="btn btn-success" id="btnConfirmSave">保存</button>
        </div>
    </div>
</div>
<div class="modal-overlay" id="loadModal">
    <div class="modal">
        <div class="modal-title">读取存档</div>
        <div class="save-slots" id="loadSlots"></div>
        <div class="modal-buttons">
            <button class="btn btn-secondary" id="btnCloseLoad">取消</button>
            <button class="btn btn-primary" id="btnConfirmLoad">读取</button>
        </div>
    </div>
</div>
<div class="modal-overlay" id="citySelectModal">
    <div class="modal">
        <div class="modal-title">选择城市</div>
        <input type="text" id="citySearch" placeholder="搜索城市..." class="search-input">
        <div class="save-slots" id="cityList"></div>
        <div class="modal-buttons">
            <button class="btn btn-secondary" id="btnCloseCitySelect">取消</button>
        </div>
    </div>
</div>
<div class="modal-overlay" id="cardSelectModal">
    <div class="modal">
        <div class="modal-title" id="cardSelectTitle">选择卡牌</div>
        <div class="save-slots" id="cardSelectList"></div>
        <div class="modal-buttons">
            <button class="btn btn-secondary" id="btnCloseCardSelect">取消</button>
        </div>
    </div>
</div>
<script>
var REGIONS = {
    '华北': ['北京市','天津市','石家庄市','唐山市','秦皇岛市','邯郸市','邢台市','保定市','张家口市','承德市','沧州市','廊坊市','衡水市','太原市','大同市','阳泉市','长治市','晋城市','朔州市','晋中市','运城市','忻州市','临汾市','吕梁市','呼和浩特市','包头市','乌海市','赤峰市','通辽市','鄂尔多斯市','呼伦贝尔市','巴彦淖尔市','乌兰察布市'],
    '东北': ['沈阳市','大连市','鞍山市','抚顺市','本溪市','丹东市','锦州市','营口市','阜新市','辽阳市','盘锦市','铁岭市','朝阳市','葫芦岛市','长春市','吉林市','四平市','辽源市','通化市','白山市','松原市','白城市','哈尔滨市','齐齐哈尔市','鸡西市','鹤岗市','双鸭山市','大庆市','伊春市','佳木斯市','七台河市','牡丹江市','黑河市','绥化市'],
    '华东': ['上海市','南京市','无锡市','徐州市','常州市','苏州市','南通市','连云港市','淮安市','盐城市','扬州市','镇江市','泰州市','宿迁市','杭州市','宁波市','温州市','嘉兴市','湖州市','绍兴市','金华市','衢州市','舟山市','台州市','丽水市','合肥市','芜湖市','蚌埠市','淮南市','马鞍山市','淮北市','铜陵市','安庆市','黄山市'],
    '华中': ['郑州市','开封市','洛阳市','平顶山市','安阳市','鹤壁市','新乡市','焦作市','濮阳市','许昌市','漯河市','三门峡市','南阳市','商丘市','信阳市','周口市','驻马店市','武汉市','黄石市','十堰市','宜昌市','襄阳市','鄂州市','荆门市','孝感市','荆州市','黄冈市','咸宁市','随州市','长沙市','株洲市','湘潭市','衡阳市'],
    '华南': ['广州市','韶关市','深圳市','珠海市','汕头市','佛山市','江门市','湛江市','茂名市','肇庆市','惠州市','梅州市','汕尾市','河源市','阳江市','清远市','东莞市','中山市','潮州市','揭阳市','云浮市','南宁市','柳州市','桂林市','梧州市','北海市','防城港市','钦州市','贵港市','玉林市','海口市','三亚市','三沙市','儋州市'],
    '西南': ['重庆市','成都市','自贡市','攀枝花市','泸州市','德阳市','绵阳市','广元市','遂宁市','内江市','乐山市','南充市','眉山市','宜宾市','广安市','达州市','雅安市','巴中市','资阳市','贵阳市','六盘水市','遵义市','安顺市','毕节市','铜仁市','昆明市','曲靖市','玉溪市','保山市','昭通市','丽江市','普洱市','临沧市'],
    '西北': ['西安市','铜川市','宝鸡市','咸阳市','渭南市','延安市','汉中市','榆林市','安康市','商洛市','兰州市','嘉峪关市','金昌市','白银市','天水市','武威市','张掖市','平凉市','酒泉市','庆阳市','定西市','陇南市','西宁市','海东市','银川市','石嘴山市','吴忠市','固原市','中卫市','乌鲁木齐市','克拉玛依市','吐鲁番市','哈密市']
};

var PLAYER_CARDS = {
    1: { name: '乘船卡', description: '可以跨过大海去其他行政区，按海域划分，乘船不能跨海域。丹东市只与威海市互通，海南省海口市和儋州市与广东广西沿海城市互通，三亚市只与三沙市互通，福州市和厦门市与新北市和高雄市互通。若抽到此卡不满意可以重新抽。', cooldown: 2 },
    2: { name: '撤退卡', description: '可以回到自己上回合去过的位置', cooldown: 2 },
    3: { name: '透视卡', description: '选定一个抓捕者或玩家，获得其上一轮的位置或者玩家的终点位置', cooldown: 2 },
    4: { name: '互通卡', description: '两方都有时可以使用进行拉群聊天，沟通后两人同意可以进行位置交换，交换后群聊解散', cooldown: 2 },
    5: { name: '双倍卡', description: '使用后本回合可以多移动1个单位，跳过的单位不算去过，但如果跳过的单位有陷阱或者抓捕者，直接淘汰', cooldown: 2 },
    6: { name: '传送卡', description: '选定自己当前所在省份一座没去过的地级，直接传送到该地级。无法在内蒙古自治区和终点所在大区使用', cooldown: 2 },
    7: { name: '清除卡', description: '清除自己最近3回合已走的城市痕迹，无法清除被抓捕者强制退回的城市痕迹', cooldown: 2 }
};

var HUNTER_SKILLS = {
    1: { name: '先声夺人', cost: 1, description: '随机获得一个玩家的当前城市位置' },
    2: { name: '定海神针', cost: 1, description: '选定全国任意一个地级设立禁区，自己和所有玩家禁止进入或经过。同一回合全国最多只能有一个禁区，设立新的禁区后原来的解封' },
    3: { name: '金币贷款', cost: 1, description: '购买下所有船票，可以直接连通隔海互通的通道' },
    4: { name: '拔旗易帜', cost: 3, description: '选定一个玩家，获得其终点位置，获得位置后抓捕者下回合起不能进入该位置' },
    5: { name: '城市试炼', cost: 4, description: '自选全国范围内一个省级，收割该省级全部宝藏，使玩家无法在该省级停留挖宝' },
    6: { name: '苟延残喘', cost: 5, description: '选定一个玩家，使其从下回合开始，冻结3回合无法行动' },
    7: { name: '抛砖引玉', cost: 6, description: '自选全国范围内一个地级行政区布置一个持续3回合的陷阱，玩家会知道陷阱所在省级，若有玩家进入该地级则直接判负' },
    8: { name: '焕然一新', cost: 7, description: '选定所在大区一个非禁区地级，直接传送到该地级，冷却10回合' },
    9: { name: '金融海啸', cost: 8, description: '强制所有玩家退回到2回合前的地级，退回的地级不能再走' },
    10: { name: '人质交换', cost: 8, description: '选定一个处于终点大区或终点大区相邻大区的玩家和自身互换位置，之后自身活动区域变为交换后所在的大区' },
    11: { name: '借尸还魂', cost: 10, description: '选定一个玩家和一座自己所在大区的地级，将其终点修改为该地级，修改后自己无法进入该地级' },
    12: { name: '惊天动地', cost: 12, description: '选定2个玩家，使其携带5回合倒计时的炸弹，炸弹爆炸会使得所在地级及接壤地级的全部玩家淘汰' }
};

var FORBIDDEN_CITIES = ['深圳市', '珠海市', '三亚市', '保山市', '普洱市', '塔城地区', '新北市', '嘉义县', '云林县'];

var gameState = {
    totalPlayers: 4,
    currentRound: 1,
    maxRounds: 20,
    endRegion: '华东',
    players: [],
    hunter: { name: '抓捕者', startPoint: '', currentLocation: '', visitedLocations: [], gold: 0, score: 0 },
    battleLogs: [],
    forbiddenCities: [],
    traps: [],
    history: [],
    historyIndex: -1,
    gameEnded: false,
    winner: '',
    quizQueue: [],
    quizCurrentIndex: 0
};

function initGame() {
    var totalPlayers = parseInt(document.getElementById('totalPlayers').value) || 4;
    var maxRounds = parseInt(document.getElementById('maxRounds').value) || 20;
    var endRegion = document.getElementById('endRegion').value || '华东';
    
    gameState.totalPlayers = totalPlayers;
    gameState.currentRound = 1;
    gameState.maxRounds = maxRounds;
    gameState.endRegion = endRegion;
    gameState.players = [];
    gameState.hunter = { name: '抓捕者', startPoint: '', currentLocation: '', visitedLocations: [], gold: 0, score: 0 };
    gameState.battleLogs = [];
    gameState.forbiddenCities = [];
    gameState.traps = [];
    gameState.history = [];
    gameState.historyIndex = -1;
    gameState.gameEnded = false;
    gameState.winner = '';
    gameState.quizQueue = [];
    gameState.quizCurrentIndex = 0;
    
    var endRegionCities = REGIONS[gameState.endRegion] || REGIONS['华东'];
    var hunterStart = endRegionCities[Math.floor(Math.random() * endRegionCities.length)];
    gameState.hunter = {
        name: '抓捕者',
        startPoint: hunterStart,
        currentLocation: hunterStart,
        visitedLocations: [hunterStart],
        gold: 0,
        score: 0
    };
    
    var regionKeys = Object.keys(REGIONS);
    for (var i = 0; i < gameState.totalPlayers; i++) {
        var region = regionKeys[i % regionKeys.length];
        var regionCities = REGIONS[region];
        var startCity = regionCities[Math.floor(Math.random() * regionCities.length)];
        var endCity = endRegionCities[Math.floor(Math.random() * endRegionCities.length)];
        gameState.players.push({
            id: i,
            name: '玩家' + (i + 1),
            startPoint: startCity,
            currentLocation: startCity,
            endPoint: endCity,
            visitedLocations: [startCity],
            cards: [],
            treasureCount: 0,
            isCaught: false,
            reachedEnd: false,
            isFrozen: false,
            frozenRounds: 0,
            bombTimer: null,
            score: 0
        });
    }
    
    addLog('system', '游戏开始！');
    saveToHistory();
    render();
}

function addLog(type, message) {
    gameState.battleLogs.push({
        type: type,
        message: message,
        timestamp: new Date().toLocaleTimeString()
    });
    if (gameState.battleLogs.length > 100) {
        gameState.battleLogs.shift();
    }
}

function escapeHtml(str) {
    if (str === null || str === undefined) return '';
    return String(str).replace(/[&<>"']/g, function(m) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m];
    });
}

function render() {
    document.getElementById('currentTurn').textContent = gameState.currentRound;
    document.getElementById('maxTurns').textContent = gameState.maxRounds;
    
    var roundType = document.getElementById('roundType');
    if (gameState.currentRound % 3 === 0) {
        roundType.innerHTML = '<span class="special-round">答题回合</span>';
    } else if (gameState.currentRound === 3 || gameState.currentRound === 6) {
        roundType.innerHTML = '<span class="special-round">抽卡回合</span>';
    } else {
        roundType.textContent = '';
    }
    
    renderPlayers();
    renderHunter();
    renderBattleLog();
    updateSelectors();
    
    document.getElementById('btnUndo').disabled = gameState.historyIndex <= 0;
    document.getElementById('btnRedo').disabled = gameState.historyIndex >= gameState.history.length - 1;
}

function renderPlayers() {
    var grid = document.getElementById('playersGrid');
    grid.innerHTML = '';
    
    if (!gameState.players || gameState.players.length === 0) {
        grid.innerHTML = '<p style="color: var(--text-secondary); padding: 16px;">玩家数据加载中...</p>';
        return;
    }
    
    for (var i = 0; i < gameState.players.length; i++) {
        (function(player) {
            var card = document.createElement('div');
            card.className = 'player-card';
            
            var statusBadge = 'status-safe';
            var statusText = '存活';
            if (player.isCaught) { statusBadge = 'status-caught'; statusText = '已被抓获'; }
            else if (player.reachedEnd) { statusBadge = 'status-arrived'; statusText = '已到达终点'; }
            else if (player.isFrozen) { statusBadge = 'status-frozen'; statusText = '冻结中 (' + player.frozenRounds + '回合)'; }
            
            var bombText = player.bombTimer ? '<div class="bomb-indicator">💣 ' + player.bombTimer + '回合</div>' : '';
            
            var cardsHtml = '';
            if (player.cards.length > 0) {
                for (var j = 0; j < player.cards.length; j++) {
                    var c = player.cards[j];
                    var name = (PLAYER_CARDS[c] && PLAYER_CARDS[c].name) || '未知卡牌';
                    cardsHtml += '<div class="card-item" data-pid="' + player.id + '" data-cidx="' + j + '">' + escapeHtml(name) + '</div>';
                }
            } else {
                cardsHtml = '<span style="color: var(--text-secondary); font-size: 12px;">暂无卡牌</span>';
            }
            
            var html = '';
            html += '<div class="player-header">';
            html += '<input type="text" class="player-name-input" data-pid="' + player.id + '" data-field="name" value="' + escapeHtml(player.name) + '">';
            html += '<span class="status-badge ' + statusBadge + '">' + statusText + '</span>';
            html += '</div>';
            html += '<div class="player-info">';
            html += '<div class="info-item"><label>起点</label>';
            html += '<input type="text" data-pid="' + player.id + '" data-field="startPoint" value="' + escapeHtml(player.startPoint) + '">';
            html += '</div>';
            html += '<div class="info-item"><label>终点</label>';
            html += '<input type="text" data-pid="' + player.id + '" data-field="endPoint" value="' + escapeHtml(player.endPoint) + '">';
            html += '</div>';
            html += '<div class="info-item"><label>当前位置</label>';
            html += '<input type="text" value="' + escapeHtml(player.currentLocation) + '" readonly data-pid="' + player.id + '" data-action="selectCity">';
            html += '</div>';
            html += '<div class="info-item"><label>挖宝次数</label>';
            html += '<div><span class="treasure-count">' + player.treasureCount + '/5</span>';
            html += '<div class="progress-bar"><div class="progress-fill" style="width: ' + ((player.treasureCount / 5) * 100) + '%"></div></div>';
            html += '</div></div>';
            html += '</div>';
            html += '<div class="cards-section">';
            html += '<div class="cards-header">';
            html += '<span>卡牌列表</span>';
            html += '<div class="card-buttons">';
            html += '<button class="btn btn-secondary btn-small" data-add-card="1" data-pid="' + player.id + '">随机1张</button>';
            html += '<button class="btn btn-secondary btn-small" data-add-card="3" data-pid="' + player.id + '">随机3张</button>';
            html += '<button class="btn btn-secondary btn-small" data-add-card="choose" data-pid="' + player.id + '">自选</button>';
            html += '</div>';
            html += '</div>';
            html += '<div class="cards-list">' + cardsHtml + '</div>';
            html += '</div>';
            html += bombText;
            
            card.innerHTML = html;
            grid.appendChild(card);
        })(gameState.players[i]);
    }
    
    grid.querySelectorAll('input[data-field]').forEach(function(inp) {
        inp.addEventListener('change', function() {
            var pid = parseInt(inp.getAttribute('data-pid'));
            var field = inp.getAttribute('data-field');
            var player = gameState.players.find(function(p){ return p.id === pid; });
            if (player) player[field] = inp.value;
            if (field === 'name') updateSelectors();
        });
    });
    grid.querySelectorAll('input[data-action="selectCity"]').forEach(function(inp) {
        inp.addEventListener('click', function() {
            var pid = parseInt(inp.getAttribute('data-pid'));
            showCitySelector(pid);
        });
    });
    grid.querySelectorAll('button[data-add-card]').forEach(function(btn) {
        btn.addEventListener('click', function() {
            var mode = btn.getAttribute('data-add-card');
            var pid = parseInt(btn.getAttribute('data-pid'));
            if (mode === '1') {
                addRandomCard(pid, 1);
            } else if (mode === '3') {
                addRandomCard(pid, 3);
            } else if (mode === 'choose') {
                showCardSelectModal(pid);
            }
        });
    });
    grid.querySelectorAll('.card-item').forEach(function(div) {
        div.addEventListener('click', function() {
            var pid = parseInt(div.getAttribute('data-pid'));
            var cidx = parseInt(div.getAttribute('data-cidx'));
            useCard(pid, cidx);
        });
    });
}

function renderHunter() {
    document.getElementById('hunterName').value = gameState.hunter.name;
    document.getElementById('hunterStart').value = gameState.hunter.startPoint;
    document.getElementById('hunterLocation').value = gameState.hunter.currentLocation;
    document.getElementById('hunterGold').textContent = gameState.hunter.gold;
    
    var forbiddenTags = document.getElementById('forbiddenCityTags');
    if (gameState.forbiddenCities.length > 0) {
        forbiddenTags.innerHTML = gameState.forbiddenCities.map(function(c) { return '<span class="forbidden-city-tag">' + escapeHtml(c) + '</span>'; }).join('');
    } else {
        forbiddenTags.innerHTML = '<span style="color: var(--text-secondary); font-size: 12px;">暂无禁区</span>';
    }
}

function renderBattleLog() {
    var log = document.getElementById('battleLog');
    log.innerHTML = gameState.battleLogs.map(function(entry) {
        return '<div class="log-item log-' + entry.type + '"><span class="log-timestamp">' + entry.timestamp + '</span><span class="log-message">' + escapeHtml(entry.message) + '</span></div>';
    }).join('');
    log.scrollTop = log.scrollHeight;
}

function updateSelectors() {
    var userSelect = document.getElementById('playerUserSelect');
    var targetSelect = document.getElementById('playerTargetSelect');
    var hunterTargetSelect = document.getElementById('hunterTargetSelect');
    
    var activePlayers = gameState.players.filter(function(p) { return !p.isCaught && !p.reachedEnd; });
    
    userSelect.innerHTML = '<option value="">选择使用者</option>' + 
        activePlayers.map(function(p) { return '<option value="' + p.id + '">' + escapeHtml(p.name) + '</option>'; }).join('');
    
    targetSelect.innerHTML = '<option value="">选择目标玩家</option>' + 
        activePlayers.map(function(p) { return '<option value="' + p.id + '">' + escapeHtml(p.name) + '</option>'; }).join('');
    
    hunterTargetSelect.innerHTML = '<option value="">选择目标玩家</option>' + 
        activePlayers.map(function(p) { return '<option value="' + p.id + '">' + escapeHtml(p.name) + '</option>'; }).join('');
    
    updatePlayerCardsDisplay();
}

function updatePlayerCardsDisplay() {
    var userId = parseInt(document.getElementById('playerUserSelect').value);
    var display = document.getElementById('playerCardsDisplay');
    
    if (isNaN(userId)) {
        display.textContent = '请先选择使用者';
        return;
    }
    
    var player = gameState.players.find(function(p) { return p.id === userId; });
    if (!player) {
        display.textContent = '玩家不存在';
        return;
    }
    
    if (player.cards.length === 0) {
        display.textContent = '该玩家暂无卡牌';
    } else {
        var cardNames = player.cards.map(function(c) { return PLAYER_CARDS[c] ? PLAYER_CARDS[c].name : '未知卡牌'; });
        display.textContent = '当前卡牌: ' + cardNames.join('、');
    }
}

function nextTurn() {
    if (gameState.gameEnded) return;
    
    saveToHistory();
    gameState.currentRound++;
    gameState.hunter.gold++;
    
    addLog('system', '第' + gameState.currentRound + '回合开始，抓捕者获得1金币');
    
    gameState.players.forEach(function(player) {
        if (player.isCaught || player.reachedEnd) return;
        if (player.isFrozen) {
            player.frozenRounds--;
            if (player.frozenRounds <= 0) {
                player.isFrozen = false;
                addLog('system', player.name + '解冻了');
            }
        }
        if (player.bombTimer) {
            player.bombTimer--;
            if (player.bombTimer <= 0) {
                player.isCaught = true;
                addLog('caught', player.name + '的炸弹爆炸，被淘汰！');
            }
        }
    });
    
    gameState.traps = gameState.traps.filter(function(t) { return t.rounds > 1; }).map(function(t) { return { city: t.city, rounds: t.rounds - 1 }; });
    
    if (gameState.currentRound === 3 || gameState.currentRound === 6) {
        drawRandomCard();
    }
    
    if (gameState.currentRound % 3 === 0) {
        var activeCount = gameState.players.filter(function(p) { return !p.isCaught && !p.reachedEnd; }).length;
        if (activeCount > 1) {
            startQuizSession();
        }
    }
    
    checkGameEnd();
    render();
}

function drawRandomCard() {
    gameState.players.forEach(function(player) {
        if (player.isCaught || player.reachedEnd) return;
        var cardId = Math.floor(Math.random() * 7) + 1;
        if (cardId === 1) cardId = Math.floor(Math.random() * 7) + 1;
        player.cards.push(cardId);
        addLog('move', player.name + '获得了' + PLAYER_CARDS[cardId].name);
    });
}

var currentSelectingPlayer = null;
var currentCardSelectPlayer = null;
var currentCardChoices = [];

function showCitySelector(playerId) {
    currentSelectingPlayer = playerId;
    document.getElementById('citySelectModal').classList.add('show');
    renderCityList();
}

function closeCitySelectModal() {
    document.getElementById('citySelectModal').classList.remove('show');
    currentSelectingPlayer = null;
}

function renderCityList() {
    var list = document.getElementById('cityList');
    var search = document.getElementById('citySearch').value.toLowerCase();
    var cities = [];
    Object.values(REGIONS).forEach(function(rc) { cities = cities.concat(rc); });
    var filtered = cities.filter(function(c) { return c.toLowerCase().indexOf(search) >= 0; });
    var html = '';
    for (var i = 0; i < filtered.length; i++) {
        var city = filtered[i];
        var isForbidden = gameState.forbiddenCities.indexOf(city) >= 0;
        var player = null;
        if (currentSelectingPlayer !== null) {
            player = gameState.players.find(function(p) { return p.id === currentSelectingPlayer; });
        }
        var isVisited = player && player.visitedLocations.indexOf(city) >= 0;
        var disabled = isForbidden || isVisited;
        var style = 'cursor:' + (disabled ? 'not-allowed' : 'pointer') + ';opacity:' + (disabled ? '0.5' : '1') + ';';
        html += '<div class="log-item" style="' + style + '" data-city="' + escapeHtml(city) + '">' + escapeHtml(city) + (isForbidden ? ' (禁区)' : '') + (isVisited ? ' (已访问)' : '') + '</div>';
    }
    list.innerHTML = html;
    list.querySelectorAll('.log-item').forEach(function(div) {
        div.addEventListener('click', function() {
            var city = div.getAttribute('data-city');
            selectCity(city);
        });
    });
}

function selectCity(city) {
    if (currentSelectingPlayer === null) return;
    var player = gameState.players.find(function(p) { return p.id === currentSelectingPlayer; });
    if (!player) return;
    if (gameState.forbiddenCities.indexOf(city) >= 0) { alert('该城市是禁区，无法进入'); return; }
    if (player.visitedLocations.indexOf(city) >= 0) { alert('已访问过该城市，无法再次前往'); return; }
    
    player.currentLocation = city;
    player.visitedLocations.push(city);
    addLog('move', player.name + '移动到了' + city);
    
    if (city === player.endPoint) {
        player.reachedEnd = true;
        player.score += 3;
        addLog('arrival', '***' + player.name + '已到达终点！***');
    }
    
    checkTrap(player);
    checkCaught(player);
    closeCitySelectModal();
    checkGameEnd();
    render();
}

function checkTrap(player) {
    var trap = gameState.traps.find(function(t) { return t.city === player.currentLocation; });
    if (trap) {
        player.isCaught = true;
        addLog('caught', player.name + '掉入陷阱，被淘汰！');
    }
}

function checkCaught(player) {
    if (player.currentLocation === gameState.hunter.currentLocation) {
        player.isCaught = true;
        addLog('caught', player.name + '被抓捕者抓获！');
    }
}

function addRandomCard(playerId, count) {
    var player = gameState.players.find(function(p) { return p.id === playerId; });
    if (!player) return;
    for (var i = 0; i < count; i++) {
        var cardId = Math.floor(Math.random() * 7) + 1;
        player.cards.push(cardId);
    }
    addLog('move', player.name + '随机添加了' + count + '张卡牌');
    render();
}

function showCardSelectModal(playerId) {
    currentCardSelectPlayer = playerId;
    currentCardChoices = [];
    for (var i = 0; i < 7; i++) {
        currentCardChoices.push(Math.floor(Math.random() * 7) + 1);
    }
    document.getElementById('cardSelectTitle').textContent = '为' + (gameState.players.find(function(p){return p.id===playerId;}).name) + '选择一张卡牌';
    var list = document.getElementById('cardSelectList');
    var html = '';
    for (var j = 0; j < currentCardChoices.length; j++) {
        (function(cardId, idx) {
            var name = PLAYER_CARDS[cardId].name;
            var desc = PLAYER_CARDS[cardId].description;
            html += '<div class="save-slot" data-cardidx="' + idx + '" style="cursor:pointer;">';
            html += '<div class="save-info"><span class="save-name">' + escapeHtml(name) + '</span></div>';
            html += '<div class="save-meta">' + escapeHtml(desc) + '</div>';
            html += '</div>';
        })(currentCardChoices[j], j);
    }
    list.innerHTML = html;
    list.querySelectorAll('.save-slot').forEach(function(div) {
        div.addEventListener('click', function() {
            var idx = parseInt(div.getAttribute('data-cardidx'));
            selectCardFromChoice(idx);
        });
    });
    document.getElementById('cardSelectModal').classList.add('show');
}

function closeCardSelectModal() {
    document.getElementById('cardSelectModal').classList.remove('show');
    currentCardSelectPlayer = null;
    currentCardChoices = [];
}

function selectCardFromChoice(idx) {
    if (currentCardSelectPlayer === null) return;
    var cardId = currentCardChoices[idx];
    var player = gameState.players.find(function(p) { return p.id === currentCardSelectPlayer; });
    if (player) {
        player.cards.push(cardId);
        addLog('move', player.name + '自选获得' + PLAYER_CARDS[cardId].name);
    }
    closeCardSelectModal();
    render();
}

function useCard(playerId, cardIndex) {
    var player = gameState.players.find(function(p) { return p.id === playerId; });
    if (!player || player.isCaught || player.reachedEnd) return;
    if (cardIndex < 0 || cardIndex >= player.cards.length) return;
    var cardId = player.cards[cardIndex];
    player.cards.splice(cardIndex, 1);
    addLog('skill', player.name + '使用了' + PLAYER_CARDS[cardId].name);
    
    if (cardId === 2) {
        if (player.visitedLocations.length >= 2) {
            var prev = player.visitedLocations[player.visitedLocations.length - 2];
            player.currentLocation = prev;
            addLog('move', player.name + '使用撤退卡回到了' + prev);
        }
    } else if (cardId === 5) {
        addLog('skill', player.name + '使用双倍卡，可以多移动一次');
    } else if (cardId === 7) {
        if (player.visitedLocations.length > 3) {
            player.visitedLocations = player.visitedLocations.slice(0, -3);
            addLog('skill', player.name + '使用清除卡清除了最近3回合的痕迹');
        }
    }
    
    checkTrap(player);
    checkCaught(player);
    checkGameEnd();
    render();
}

function updatePlayerSkillInfo() {
    var skillId = parseInt(document.getElementById('playerSkillSelect').value);
    var info = document.getElementById('playerSkillInfo');
    if (!skillId) { info.textContent = '请选择技能卡查看详情'; return; }
    info.textContent = PLAYER_CARDS[skillId].description;
}

function updateHunterSkillInfo() {
    var skillId = parseInt(document.getElementById('hunterSkillSelect').value);
    var info = document.getElementById('hunterSkillInfo');
    if (!skillId) { info.textContent = '请选择技能查看详情'; return; }
    info.textContent = HUNTER_SKILLS[skillId].description;
}

function usePlayerSkill() {
    var userId = parseInt(document.getElementById('playerUserSelect').value);
    var skillId = parseInt(document.getElementById('playerSkillSelect').value);
    var targetId = parseInt(document.getElementById('playerTargetSelect').value);
    
    if (isNaN(userId)) { alert('请选择使用者'); return; }
    if (!skillId) { alert('请选择技能卡'); return; }
    
    var player = gameState.players.find(function(p) { return p.id === userId; });
    if (!player || player.isCaught || player.reachedEnd) { alert('玩家不可用'); return; }
    if (player.cards.indexOf(skillId) < 0) { alert('该玩家没有此技能卡'); return; }
    
    player.cards = player.cards.filter(function(c) { return c !== skillId; });
    addLog('skill', player.name + '使用了' + PLAYER_CARDS[skillId].name);
    
    if (skillId === 3 && !isNaN(targetId)) {
        var target = gameState.players.find(function(p) { return p.id === targetId; });
        if (target) addLog('skill', '透视结果：' + target.name + '的终点是' + target.endPoint);
    } else if (skillId === 4 && !isNaN(targetId)) {
        var target2 = gameState.players.find(function(p) { return p.id === targetId; });
        if (target2) addLog('skill', '与' + target2.name + '建立互通，可以进行位置交换');
    }
    
    document.getElementById('playerSkillSelect').value = '';
    updatePlayerSkillInfo();
    checkGameEnd();
    render();
}

function useHunterSkill() {
    var skillId = parseInt(document.getElementById('hunterSkillSelect').value);
    var targetId = parseInt(document.getElementById('hunterTargetSelect').value);
    
    if (!skillId) { alert('请选择技能'); return; }
    var skill = HUNTER_SKILLS[skillId];
    if (gameState.hunter.gold < skill.cost) { alert('金币不足！'); return; }
    
    gameState.hunter.gold -= skill.cost;
    addLog('skill', '抓捕者使用' + skill.name + '，消耗' + skill.cost + '金币');
    
    if (skillId === 1) {
        var aps = gameState.players.filter(function(p) { return !p.isCaught && !p.reachedEnd; });
        if (aps.length > 0) {
            var rp = aps[Math.floor(Math.random() * aps.length)];
            addLog('skill', '发现' + rp.name + '在' + rp.currentLocation);
        }
    } else if (skillId === 2) {
        var city = prompt('请输入要设立禁区的城市：');
        if (city && FORBIDDEN_CITIES.indexOf(city) < 0) {
            gameState.forbiddenCities = [city];
            addLog('skill', '设立禁区：' + city);
        } else if (FORBIDDEN_CITIES.indexOf(city) >= 0) {
            alert('该城市不能设立禁区');
            gameState.hunter.gold += skill.cost;
        }
    } else if (skillId === 4) {
        if (!isNaN(targetId)) {
            var t = gameState.players.find(function(p) { return p.id === targetId; });
            if (t) addLog('skill', '得知' + t.name + '的终点是' + t.endPoint);
        }
    } else if (skillId === 6) {
        if (!isNaN(targetId)) {
            var t2 = gameState.players.find(function(p) { return p.id === targetId; });
            if (t2) {
                t2.isFrozen = true;
                t2.frozenRounds = 3;
                addLog('skill', t2.name + '被冻结3回合');
            }
        }
    } else if (skillId === 7) {
        var trapCity = prompt('请输入要布置陷阱的城市：');
        if (trapCity) {
            var hasEnd = gameState.players.some(function(p) { return p.endPoint === trapCity; });
            if (hasEnd) {
                alert('不能在玩家终点布置陷阱');
                gameState.hunter.gold += skill.cost;
            } else {
                gameState.traps.push({ city: trapCity, rounds: 3 });
                addLog('skill', '在' + trapCity + '布置了陷阱（持续3回合）');
            }
        }
    } else if (skillId === 9) {
        gameState.players.forEach(function(player) {
            if (player.isCaught || player.reachedEnd || player.isFrozen) return;
            if (player.visitedLocations.length >= 3) {
                var old = player.visitedLocations[player.visitedLocations.length - 3];
                player.currentLocation = old;
                addLog('move', player.name + '被强制退回' + old);
                checkCaught(player);
            }
        });
    } else if (skillId === 12) {
        var targets = [];
        gameState.players.forEach(function(player) {
            if (!player.isCaught && !player.reachedEnd && targets.length < 2) {
                targets.push(player);
                player.bombTimer = 5;
            }
        });
        addLog('skill', '给' + targets.map(function(t) { return t.name; }).join('、') + '放置了炸弹（5回合后爆炸）');
    }
    
    document.getElementById('hunterSkillSelect').value = '';
    updateHunterSkillInfo();
    checkGameEnd();
    render();
}

function checkGameEnd() {
    var alive = gameState.players.filter(function(p) { return !p.isCaught && !p.reachedEnd; });
    var caught = gameState.players.filter(function(p) { return p.isCaught; });
    var arrived = gameState.players.filter(function(p) { return p.reachedEnd; });
    
    gameState.players.forEach(function(p) { p.score = 1; });
    gameState.hunter.score = 1;
    
    arrived.forEach(function(p) { p.score += 3; });
    gameState.hunter.score += caught.length * 4;
    
    if (caught.length >= Math.ceil(gameState.totalPlayers / 2)) {
        gameState.gameEnded = true;
        gameState.winner = '抓捕者';
        addLog('system', '游戏结束！抓捕者获胜！');
    } else if (arrived.length >= Math.ceil(gameState.totalPlayers / 2)) {
        gameState.gameEnded = true;
        gameState.winner = '玩家';
        addLog('system', '游戏结束！玩家团队获胜！');
    } else if (alive.length === 0) {
        gameState.gameEnded = true;
        gameState.winner = caught.length > arrived.length ? '抓捕者' : '玩家';
        addLog('system', '游戏结束！');
    }
}

function saveToHistory() {
    gameState.history = gameState.history.slice(0, gameState.historyIndex + 1);
    gameState.history.push(JSON.parse(JSON.stringify(gameState)));
    gameState.historyIndex++;
    if (gameState.history.length > 20) {
        gameState.history.shift();
        gameState.historyIndex--;
    }
}

function undoTurn() {
    if (gameState.historyIndex <= 0) return;
    gameState.historyIndex--;
    var prev = JSON.parse(JSON.stringify(gameState.history[gameState.historyIndex]));
    Object.keys(prev).forEach(function(key) { gameState[key] = prev[key]; });
    render();
}

function redoTurn() {
    if (gameState.historyIndex >= gameState.history.length - 1) return;
    gameState.historyIndex++;
    var next = JSON.parse(JSON.stringify(gameState.history[gameState.historyIndex]));
    Object.keys(next).forEach(function(key) { gameState[key] = next[key]; });
    render();
}

function resetGame() {
    if (!confirm('确定要重置游戏吗？所有进度将丢失')) return;
    initGame();
}

var selectedSaveIndex = -1;
var selectedLoadIndex = -1;

function saveGame() {
    document.getElementById('saveModal').classList.add('show');
    renderSaveSlots();
}

function closeSaveModal() {
    document.getElementById('saveModal').classList.remove('show');
}

function renderSaveSlots() {
    var slots = document.getElementById('saveSlots');
    var saves = JSON.parse(localStorage.getItem('gameSaves') || '[]');
    if (saves.length === 0) { slots.innerHTML = '<span style="color: var(--text-secondary);">暂无存档</span>'; return; }
    slots.innerHTML = saves.map(function(save, index) {
        return '<div class="save-slot" data-saveidx="' + index + '"><div class="save-info"><span class="save-name">' + escapeHtml(save.name) + '</span><span class="save-date">' + escapeHtml(save.date) + '</span></div><div class="save-meta">回合 ' + save.state.currentRound + '/' + save.state.maxRounds + ' | ' + save.state.players.length + '人</div></div>';
    }).join('');
    slots.querySelectorAll('.save-slot').forEach(function(div) {
        div.addEventListener('click', function() {
            selectedSaveIndex = parseInt(div.getAttribute('data-saveidx'));
            slots.querySelectorAll('.save-slot').forEach(function(d) { d.style.borderColor = 'var(--border-color)'; });
            div.style.borderColor = 'var(--accent-blue)';
        });
    });
}

function confirmSave() {
    var name = document.getElementById('saveName').value || ('存档 ' + new Date().toLocaleDateString());
    var saveData = { name: name, date: new Date().toLocaleString(), state: JSON.parse(JSON.stringify(gameState)) };
    var saves = JSON.parse(localStorage.getItem('gameSaves') || '[]');
    if (selectedSaveIndex >= 0) saves[selectedSaveIndex] = saveData; else saves.push(saveData);
    localStorage.setItem('gameSaves', JSON.stringify(saves));
    alert('存档成功！');
    closeSaveModal();
    document.getElementById('saveName').value = '';
    selectedSaveIndex = -1;
}

function loadGame() {
    document.getElementById('loadModal').classList.add('show');
    renderLoadSlots();
}

function closeLoadModal() {
    document.getElementById('loadModal').classList.remove('show');
}

function renderLoadSlots() {
    var slots = document.getElementById('loadSlots');
    var saves = JSON.parse(localStorage.getItem('gameSaves') || '[]');
    if (saves.length === 0) { slots.innerHTML = '<span style="color: var(--text-secondary);">暂无存档</span>'; return; }
    slots.innerHTML = saves.map(function(save, index) {
        return '<div class="save-slot" data-loadidx="' + index + '"><div class="save-info"><span class="save-name">' + escapeHtml(save.name) + '</span><span class="save-date">' + escapeHtml(save.date) + '</span></div><div class="save-meta">回合 ' + save.state.currentRound + '/' + save.state.maxRounds + ' | ' + save.state.players.length + '人</div></div>';
    }).join('');
    slots.querySelectorAll('.save-slot').forEach(function(div) {
        div.addEventListener('click', function() {
            selectedLoadIndex = parseInt(div.getAttribute('data-loadidx'));
            slots.querySelectorAll('.save-slot').forEach(function(d) { d.style.borderColor = 'var(--border-color)'; });
            div.style.borderColor = 'var(--accent-blue)';
        });
    });
}

function confirmLoad() {
    if (selectedLoadIndex < 0) { alert('请选择一个存档'); return; }
    var saves = JSON.parse(localStorage.getItem('gameSaves') || '[]');
    var saveData = saves[selectedLoadIndex];
    Object.keys(saveData.state).forEach(function(key) { gameState[key] = saveData.state[key]; });
    alert('读取成功！');
    closeLoadModal();
    selectedLoadIndex = -1;
    render();
}

// 答题系统：按玩家顺序逐个判断
function startQuizSession() {
    gameState.quizQueue = gameState.players.filter(function(p) { return !p.isCaught && !p.reachedEnd; });
    gameState.quizCurrentIndex = 0;
    if (gameState.quizQueue.length > 0) {
        showQuizForCurrent();
    }
}

function showQuizForCurrent() {
    if (gameState.quizCurrentIndex >= gameState.quizQueue.length) {
        closeQuizModal();
        return;
    }
    var player = gameState.quizQueue[gameState.quizCurrentIndex];
    document.getElementById('quizRound').textContent = gameState.currentRound;
    document.getElementById('quizPlayerInfo').innerHTML = 
        '第 <span id="quizRound">' + gameState.currentRound + '</span> 回合答题<br>' +
        '<strong>' + escapeHtml(player.name) + '</strong> 是否答对？';
    document.getElementById('quizModal').classList.add('show');
}

function handleQuizResult(correct) {
    if (gameState.quizCurrentIndex >= gameState.quizQueue.length) {
        closeQuizModal();
        return;
    }
    var player = gameState.quizQueue[gameState.quizCurrentIndex];
    
    if (correct) {
        addLog('quiz', player.name + '答题正确！获得技能卡奖励');
        var cardId = Math.floor(Math.random() * 7) + 1;
        player.cards.push(cardId);
        addLog('move', player.name + '获得了' + PLAYER_CARDS[cardId].name);
    } else {
        addLog('quiz', player.name + '答题错误，没有奖励');
    }
    
    gameState.quizCurrentIndex++;
    
    if (gameState.quizCurrentIndex < gameState.quizQueue.length) {
        showQuizForCurrent();
    } else {
        closeQuizModal();
        render();
    }
}

function handleQuizSkip() {
    addLog('system', '跳过了当前玩家的答题');
    gameState.quizCurrentIndex++;
    if (gameState.quizCurrentIndex < gameState.quizQueue.length) {
        showQuizForCurrent();
    } else {
        closeQuizModal();
        render();
    }
}

function showQuizModal() {
    startQuizSession();
}

function closeQuizModal() {
    document.getElementById('quizModal').classList.remove('show');
}

function bindEvents() {
    document.getElementById('btnNextTurn').addEventListener('click', nextTurn);
    document.getElementById('btnShowQuiz').addEventListener('click', showQuizModal);
    document.getElementById('btnReset').addEventListener('click', resetGame);
    document.getElementById('btnSave').addEventListener('click', saveGame);
    document.getElementById('btnLoad').addEventListener('click', loadGame);
    document.getElementById('btnUndo').addEventListener('click', undoTurn);
    document.getElementById('btnRedo').addEventListener('click', redoTurn);
    document.getElementById('totalPlayers').addEventListener('change', initGame);
    document.getElementById('maxRounds').addEventListener('change', function() { gameState.maxRounds = parseInt(document.getElementById('maxRounds').value); render(); });
    document.getElementById('endRegion').addEventListener('change', initGame);
    document.getElementById('hunterName').addEventListener('change', function() { gameState.hunter.name = document.getElementById('hunterName').value; render(); });
    document.getElementById('playerUserSelect').addEventListener('change', updatePlayerCardsDisplay);
    document.getElementById('playerSkillSelect').addEventListener('change', updatePlayerSkillInfo);
    document.getElementById('hunterSkillSelect').addEventListener('change', updateHunterSkillInfo);
    document.getElementById('btnUsePlayerSkill').addEventListener('click', usePlayerSkill);
    document.getElementById('btnUseHunterSkill').addEventListener('click', useHunterSkill);
    document.getElementById('quizCorrect').addEventListener('click', function() { handleQuizResult(true); });
    document.getElementById('quizWrong').addEventListener('click', function() { handleQuizResult(false); });
    document.getElementById('quizSkip').addEventListener('click', handleQuizSkip);
    document.getElementById('btnCloseSave').addEventListener('click', closeSaveModal);
    document.getElementById('btnConfirmSave').addEventListener('click', confirmSave);
    document.getElementById('btnCloseLoad').addEventListener('click', closeLoadModal);
    document.getElementById('btnConfirmLoad').addEventListener('click', confirmLoad);
    document.getElementById('btnCloseCitySelect').addEventListener('click', closeCitySelectModal);
    document.getElementById('citySearch').addEventListener('input', renderCityList);
    document.getElementById('btnCloseCardSelect').addEventListener('click', closeCardSelectModal);
}

bindEvents();
initGame();
</script>
</body>
</html>'''

with open('f:\\抓人\\game.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('File created successfully, size:', len(html), 'bytes')
