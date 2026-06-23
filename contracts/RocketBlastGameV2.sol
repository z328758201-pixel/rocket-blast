// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import "@openzeppelin/contracts/security/ReentrancyGuard.sol";

/**
 * @title RocketBlastGameV2
 * @dev 火箭大爆炸遊戲合約 V2
 * 
 * 遊戲規則：
 * 1. 每 10 次為一輪
 * 2. 每次消耗燃料費
 * 3. 每次遊戲單獨結算分數
 * 4. 單次最高分獲得獎勵
 * 5. 各幣種獨立輪次
 * 6. 如果分數相同，獎勵平分
 */
contract RocketBlastGameV2 is ReentrancyGuard {
    // ====== 結構體 ======
    struct GameRound {
        address token;           // 代幣地址
        string name;            // 幣種名稱
        uint256 fuelCost;       // 燃料費
        uint8 gameCount;        // 當前遊戲次數 (0-10)
        uint256 round;          // 當前輪次
        uint256 totalRounds;    // 總輪次
        uint256 poolAmount;     // 獎池金額
        address[] bestPlayers;  // 最高分玩家列表（可能有多個）
        uint256 bestScore;      // 最高分
    }

    // ====== 狀態變數 ======
    address public owner;
    uint256 public feePercentage = 10; // 10% 管理費
    address public constant feeReceiver = 0x6b6278b766b7db9b347e0dabb4C8bf4F6f09B429;

    // 幣種配置
    mapping(address => GameRound) public games;
    address[] public supportedTokens;

    // 玩家記錄
    mapping(address => mapping(address => uint256)) public playerScores; // player => token => bestScore

    // ====== 事件 ======
    event GameJoined(address indexed token, address indexed player, uint256 round, uint8 position);
    event GameCompleted(address indexed token, address indexed player, uint256 round, uint256 score);
    event RoundCompleted(address indexed token, uint256 round, address[] winners, uint256 prizePerWinner);
    event FundsWithdrawn(address indexed token, uint256 amount);

    // ====== 修飾符 ======
    modifier onlyOwner() {
        require(msg.sender == owner, "Not owner");
        _;
    }

    // ====== 構造函數 ======
    constructor() {
        owner = msg.sender;
        
        // 初始化支持的代幣
        _addToken(0xCae117ca6Bc8A341D2E7207F30E180f0e5618B9D, "ARK", 0.1 ether);
        _addToken(0x55d398326f99059fF775485246999027B3197955, "USDT", 1 ether);
        _addToken(0x7cc151c2Ee1016d7b586fb818759B6ae07719999, "SAC", 0.1 ether);
        _addToken(0x8D65744527f55d0b2338350912d5C99A81ddF0e2, "Pro", 0.1 ether);
        _addToken(0xe04f8DBe78eF1A5B2CfC99C8c45bd6a3DB6d1913, "ODY", 0.1 ether);
    }

    // ====== 內部函數 ======
    function _addToken(address token, string memory name, uint256 fuelCost) internal {
        supportedTokens.push(token);
        games[token] = GameRound({
            token: token,
            name: name,
            fuelCost: fuelCost,
            gameCount: 0,
            round: 1,
            totalRounds: 0,
            poolAmount: 0,
            bestPlayers: new address[](0),
            bestScore: 0
        });
    }

    // ====== 遊戲邏輯 ======
    function joinGame(address token) external nonReentrant {
        GameRound storage game = games[token];
        require(game.token != address(0), "Token not supported");
        require(msg.sender != address(0), "Invalid player");

        // 轉帳燃料費
        IERC20(token).transferFrom(msg.sender, address(this), game.fuelCost);

        // 更新獎池
        game.poolAmount += game.fuelCost;

        // 記錄玩家
        game.gameCount++;

        emit GameJoined(token, msg.sender, game.round, game.gameCount);
    }

    function submitScore(address token, uint256 score) external nonReentrant {
        GameRound storage game = games[token];
        require(game.token != address(0), "Token not supported");
        require(score > 0 && score <= 1000, "Invalid score");

        // 更新玩家最高分
        if (score > playerScores[msg.sender][token]) {
            playerScores[msg.sender][token] = score;
        }

        // 更新遊戲最高分
        if (score > game.bestScore) {
            // 新的最高分，清除之前的最高分玩家
            delete game.bestPlayers;
            game.bestPlayers.push(msg.sender);
            game.bestScore = score;
        } else if (score == game.bestScore) {
            // 相同的最高分，添加到玩家列表
            // 檢查玩家是否已經在列表中
            bool alreadyExists = false;
            for (uint256 i = 0; i < game.bestPlayers.length; i++) {
                if (game.bestPlayers[i] == msg.sender) {
                    alreadyExists = true;
                    break;
                }
            }
            if (!alreadyExists) {
                game.bestPlayers.push(msg.sender);
            }
        }

        emit GameCompleted(token, msg.sender, game.round, score);

        // 檢查是否完成一輪 (10次)
        if (game.gameCount >= 10) {
            _completeRound(token);
        }
    }

    function _completeRound(address token) internal {
        GameRound storage game = games[token];
        
        // 計算獎金 (90%)
        uint256 totalPrize = (game.poolAmount * 90) / 100;
        
        // 計算管理費 (10%)
        uint256 fee = (game.poolAmount * feePercentage) / 100;

        // 轉獎金給最高分玩家
        if (game.bestPlayers.length > 0 && game.bestScore > 0) {
            // 計算每個玩家的獎金
            uint256 prizePerWinner = totalPrize / game.bestPlayers.length;
            
            // 轉獎金給每個最高分玩家
            for (uint256 i = 0; i < game.bestPlayers.length; i++) {
                IERC20(token).transfer(game.bestPlayers[i], prizePerWinner);
            }
            
            emit RoundCompleted(token, game.round, game.bestPlayers, prizePerWinner);
        }

        // 轉管理費
        if (fee > 0) {
            IERC20(token).transfer(feeReceiver, fee);
        }

        // 重置輪次
        game.gameCount = 0;
        game.round++;
        game.totalRounds++;
        game.poolAmount = 0;
        delete game.bestPlayers;
        game.bestScore = 0;
    }

    // ====== 查詢函數 ======
    function getSupportedTokens() external view returns (address[] memory) {
        return supportedTokens;
    }

    function getGameInfo(address token) external view returns (
        address tokenAddr,
        string memory name,
        uint256 fuelCost,
        uint8 gameCount,
        address[] memory bestPlayers,
        uint256 round,
        uint256 totalRounds,
        uint256 poolAmount,
        uint256 bestScore
    ) {
        GameRound storage game = games[token];
        return (
            game.token,
            game.name,
            game.fuelCost,
            game.gameCount,
            game.bestPlayers,
            game.round,
            game.totalRounds,
            game.poolAmount,
            game.bestScore
        );
    }

    function getPlayerBestScore(address player, address token) external view returns (uint256) {
        return playerScores[player][token];
    }

    // ====== 管理函數 ======
    function withdrawFees(address token) external onlyOwner {
        uint256 balance = IERC20(token).balanceOf(address(this));
        require(balance > 0, "No balance");
        IERC20(token).transfer(owner, balance);
        emit FundsWithdrawn(token, balance);
    }

    // 丟棄 owner 權限 (不可逆)
    function renounceOwnership() external onlyOwner {
        owner = address(0);
    }
}