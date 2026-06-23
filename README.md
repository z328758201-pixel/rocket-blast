# RocketBlastGame - 火箭大爆炸遊戲合約

## 📋 合約資訊

- **合約名稱**: RocketBlastGame
- **Solidity 版本**: 0.8.20
- **網絡**: BSC Mainnet
- **管理費接收地址**: `0x6b6278b766b7db9b347e0dabb4C8bf4F6f09B429`
- **開源許可證**: MIT License

## 🎮 遊戲規則

1. **輪次計算**: 每 10 次遊戲為一輪
2. **燃料費**: 每次遊戲消耗燃料費
3. **結算方式**: 每次遊戲單獨結算分數
4. **獎勵獲得**: 單次最高分獲得獎勵
5. **幣種獨立**: 各幣種獨立輪次

## 💰 支持的代幣

| 代幣 | 合約地址 | 燃料費 |
|------|----------|--------|
| ARK | `0xCae117ca6Bc8A341D2E7207F30E180f0e5618B9D` | 0.1 |
| USDT | `0x55d398326f99059fF775485246999027B3197955` | 1 |
| SAC | `0x7cc151c2Ee1016d7b586fb818759B6ae07719999` | 0.1 |
| Pro | `0x8D65744527f55d0b2338350912d5C99A81ddF0e2` | 0.1 |
| ODY | `0xe04f8DBe78eF1A5B2CfC99C8c45bd6a3DB6d1913` | 0.1 |

## 🔧 函數說明

### 遊戲函數

#### `joinGame(address token)`
- **功能**: 加入遊戲
- **參數**: `token` - 代幣地址
- **要求**: 需要先 approve 合約代幣
- **事件**: `GameJoined(token, player, round, position)`

#### `submitScore(address token, uint256 score)`
- **功能**: 提交分數
- **參數**: 
  - `token` - 代幣地址
  - `score` - 分數 (1-1000)
- **事件**: `GameCompleted(token, player, round, score)`
- **注意**: 每 10 次自動結算

### 查詢函數

#### `getSupportedTokens()`
- **功能**: 查詢支持的代幣
- **返回**: 代幣地址陣列

#### `getGameInfo(address token)`
- **功能**: 查詢遊戲資訊
- **返回**: 
  - `tokenAddr` - 代幣地址
  - `name` - 幣種名稱
  - `fuelCost` - 燃料費
  - `gameCount` - 當前遊戲次數
  - `bestPlayer` - 最高分玩家
  - `round` - 當前輪次
  - `totalRounds` - 總輪次
  - `poolAmount` - 獎池金額
  - `bestScore` - 最高分

#### `getPlayerBestScore(address player, address token)`
- **功能**: 查詢玩家最高分
- **參數**: 
  - `player` - 玩家地址
  - `token` - 代幣地址
- **返回**: 玩家在該幣種的最高分

### 管理函數

#### `withdrawFees(address token)`
- **功能**: 提取管理費
- **要求**: 僅 owner 可調用
- **事件**: `FundsWithdrawn(token, amount)`

#### `renounceOwnership()`
- **功能**: 丟棄 owner 權限
- **要求**: 僅 owner 可調用
- **注意**: 不可逆操作

## 📊 數據結構

```solidity
struct GameRound {
    address token;           // 代幣地址
    string name;            // 幣種名稱
    uint256 fuelCost;       // 燃料費
    uint8 gameCount;        // 當前遊戲次數 (0-10)
    uint256 round;          // 當前輪次
    uint256 totalRounds;    // 總輪次
    uint256 poolAmount;     // 獎池金額
    address bestPlayer;    // 最高分玩家
    uint256 bestScore;     // 最高分
}
```

## 🔄 遊戲流程

```
1. 玩家選擇代幣
2. 呼叫 joinGame() 支付燃料費
3. 遊戲開始 → 火箭飛行 10 秒
4. 玩家引爆 → 呼叫 submitScore() 提交分數
5. 記錄分數 → 更新最高分
6. 重複 10 次 → 自動結算
7. 最高分玩家 → 獲得 90% 獎池
8. 10% → 管理費接收地址
9. 自動開始新一輪
```

## 🔐 安全機制

- **ReentrancyGuard**: 防止重入攻擊
- **onlyOwner**: 管理函數限制
- **輸入驗證**: 分數範圍 1-1000
- **地址驗證**: 防止零地址

## 🚀 部署說明

### 環境要求
- Node.js
- Hardhat
- OpenZeppelin Contracts

### 安裝依賴
```bash
npm install
```

### 編譯合約
```bash
npx hardhat compile
```

### 部署到 BSC
```bash
# 設置環境變數
export PRIVATE_KEY="your_private_key"

# 部署
npx hardhat run scripts/deploy.js --network bsc
```

### 驗證合約
```bash
npx hardhat verify --network bsc DEPLOYED_ADDRESS
```

## 📝 開源許可證

MIT License

## 📞 聯繫方式

如有問題，請聯繫項目團隊。