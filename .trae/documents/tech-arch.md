## 1. Architecture Design

```mermaid
flowchart TD
    A[前端界面] --> B[游戏状态管理]
    B --> C[数据存储]
    B --> D[游戏逻辑]
    D --> E[技能系统]
    D --> F[移动系统]
    D --> G[答题系统]
    D --> H[结算系统]
```

## 2. Technology Description
- Frontend: React@18 + tailwindcss@3 + vite
- Initialization Tool: vite-init
- Backend: None (纯前端应用)
- State Management: Zustand
- Data Storage: LocalStorage (用于存档)

## 3. Route Definitions
| Route | Purpose |
|-------|---------|
| / | 主控制台页面 |

## 4. API Definitions
无后端API，所有数据存储在本地

## 5. Data Model

### 5.1 数据模型定义

```mermaid
classDiagram
    class GameState {
        +int totalPlayers
        +int currentRound
        +int maxRounds
        +Player[] players
        +Hunter hunter
        +Log[] battleLogs
        +Card[] allCards
        +Region[] regions
        +string[] forbiddenCities
        +string[] traps
        +int[] skillCooldowns
        +boolean gameEnded
        +string winner
    }

    class Player {
        +string id
        +string name
        +string startPoint
        +string currentLocation
        +string endPoint
        +string[] visitedLocations
        +Card[] cards
        +int treasureCount
        +boolean isCaught
        +boolean reachedEnd
        +boolean isFrozen
        +int frozenRounds
        +int[] bombTimer
        +int score
    }

    class Hunter {
        +string name
        +string startPoint
        +string currentLocation
        +string[] visitedLocations
        +int gold
        +string[] ownedCities
        +int[] skillCooldowns
        +int score
        +string currentRegion
    }

    class Card {
        +int id
        +string name
        +string type
        +string description
        +int cooldown
        +boolean used
    }

    class Region {
        +string name
        +string[] provinces
        +string[] cities
    }

    class Log {
        +string id
        +string type
        +string message
        +string timestamp
        +string playerName
    }
```

### 5.2 数据定义

#### 玩家技能卡 (Card)
| ID | Name | Type | Description |
|----|------|------|-------------|
| 1 | 乘船卡 | player | 可跨海域移动 |
| 2 | 撤退卡 | player | 返回上回合位置 |
| 3 | 透视卡 | player | 查看他人位置或终点 |
| 4 | 互通卡 | player | 与他人交换位置 |
| 5 | 双倍卡 | player | 本回合多移动一次 |
| 6 | 传送卡 | player | 传送到本省未去过的地级 |
| 7 | 清除卡 | player | 清除最近3回合痕迹 |

#### 抓捕者金币技能
| Cost | Name | Description |
|------|------|-------------|
| 1 | 先声夺人 | 随机获得一个玩家当前位置 |
| 1 | 定海神针 | 设立禁区 |
| 1 | 金币贷款 | 购买所有船票 |
| 3 | 拔旗易帜 | 获得玩家终点位置 |
| 4 | 城市试炼 | 收割省级宝藏 |
| 5 | 苟延残喘 | 冻结玩家3回合 |
| 6 | 抛砖引玉 | 布置陷阱 |
| 7 | 焕然一新 | 传送至所在大区地级 |
| 8 | 金融海啸 | 强制所有玩家退回2回合前位置 |
| 8 | 人质交换 | 与玩家互换位置 |
| 10 | 借尸还魂 | 修改玩家终点 |
| 12 | 惊天动地 | 放置炸弹 |

## 6. 组件结构

```
src/
├── components/
│   ├── GameSettings.tsx      # 游戏设置区
│   ├── PlayerPanel.tsx       # 玩家信息面板
│   ├── HunterPanel.tsx       # 抓捕者信息面板
│   ├── SkillList.tsx         # 技能列表
│   ├── QuizModal.tsx         # 答题弹窗
│   ├── BattleLog.tsx         # 战斗日志
│   ├── GameControls.tsx      # 游戏控制按钮
│   ├── CitySelector.tsx      # 城市选择器
│   ├── CardList.tsx          # 卡牌列表
│   └── SelectTargetModal.tsx # 选择对手弹窗
├── stores/
│   └── gameStore.ts          # 游戏状态管理
├── data/
│   ├── regions.ts            # 地区数据
│   └── cards.ts              # 卡牌数据
├── utils/
│   ├── gameLogic.ts          # 游戏逻辑
│   └── storage.ts            # 存档管理
├── App.tsx
└── main.tsx
```

## 7. 游戏逻辑流程

### 7.1 回合流程
```mermaid
sequenceDiagram
    participant Host as 主持人
    participant Game as 游戏系统
    participant Player as 玩家
    participant Hunter as 抓捕者

    Host->>Game: 开始新回合
    Game->>Game: 增加回合数
    Game->>Player: 执行玩家操作（移动、使用技能）
    
    alt 回合数是3的倍数且玩家数>1
        Game->>Host: 显示答题选项
        Host->>Game: 选择是否答对
        Game->>Player: 发放技能卡奖励
    end
    
    Game->>Hunter: 执行抓捕者操作（移动、使用技能）
    Game->>Game: 检查游戏结束条件
    alt 游戏结束
        Game->>Game: 计算分数
        Game->>Host: 显示结算结果
    else 游戏继续
        Game->>Host: 更新战斗日志
    end
```

### 7.2 技能使用流程
```mermaid
sequenceDiagram
    participant Host as 主持人
    participant Skill as 技能系统
    participant Target as 目标选择
    participant Game as 游戏状态

    Host->>Skill: 选择技能
    alt 需要选择目标
        Skill->>Target: 弹出玩家列表
        Host->>Target: 选择目标玩家
        Target->>Skill: 返回目标
    end
    Skill->>Game: 执行技能效果
    Game->>Game: 更新游戏状态
    Game->>Game: 添加战斗日志
```

## 8. 存档系统

### 8.1 存档格式
```json
{
    "version": "1.0",
    "timestamp": "2024-01-01T00:00:00",
    "gameState": {
        "totalPlayers": 4,
        "currentRound": 5,
        "maxRounds": 20,
        "players": [...],
        "hunter": {...},
        "battleLogs": [...],
        "forbiddenCities": [...],
        "traps": [...],
        "skillCooldowns": {...}
    },
    "history": [
        {...},
        {...}
    ]
}
```

### 8.2 存档功能
- 保存当前状态到LocalStorage
- 读取历史存档
- 撤销上轮（从历史中恢复）
- 读取下轮（前进到下一个状态）