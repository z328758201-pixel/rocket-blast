from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE

# 創建文檔
doc = Document()

# 設置頁面
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.left_margin = Inches(1)
section.right_margin = Inches(1)

# 標題
title = doc.add_heading("Rocket Blast 火箭大爆炸", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph("參與指南與遊戲規則說明")
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle_run = subtitle.runs[0]
subtitle_run.font.size = Pt(16)
subtitle_run.font.color.rgb = RGBColor(0, 245, 255)

doc.add_paragraph()

# 項目資訊
doc.add_heading("一、項目資訊", 1)

info_table = doc.add_table(rows=6, cols=2, style="Table Grid")
info_table.alignment = WD_TABLE_ALIGNMENT.CENTER

info_data = [
    ("項目名稱", "Rocket Blast 火箭大爆炸"),
    ("項目類型", "BSC 區塊鏈遊戲"),
    ("遊戲官網", "https://rocket-blast-game.vercel.app"),
    ("合約地址", "0xA320B21E0C4786c05Cce4D4bab3F9e7B09A97149"),
    ("支持網絡", "BSC (Binance Smart Chain)"),
    ("支持錢包", "TP 錢包、MetaMask"),
]

for i, (key, value) in enumerate(info_data):
    info_table.rows[i].cells[0].text = key
    info_table.rows[i].cells[1].text = value

doc.add_paragraph()

# 參與指南
doc.add_heading("二、參與指南", 1)

doc.add_heading("2.1 準備工作", 2)

steps = [
    "安裝錢包：下載並安裝 TP 錢包或 MetaMask",
    "創建錢包：按照提示創建新錢包，備份助記詞",
    "切換網絡：在錢包中切換到 BSC 網絡",
    "準備代幣：準備足夠的代幣用於支付燃料費",
]

for step in steps:
    doc.add_paragraph(step, style="List Bullet")

doc.add_paragraph()

doc.add_heading("2.2 連接錢包", 2)

connect_steps = [
    "打開遊戲官網：https://rocket-blast-game.vercel.app",
    "點擊右上角「連接錢包」按鈕",
    "在彈出的錢包界面中選擇你的錢包",
    "確認連接請求",
    "連接成功後，右上角顯示你的錢包地址",
]

for i, step in enumerate(connect_steps, 1):
    doc.add_paragraph(f"{i}. {step}")

doc.add_paragraph()

doc.add_heading("2.3 開始遊戲", 2)

game_steps = [
    "選擇代幣：在左側面板選擇要使用的代幣（ARK/USDT/SAC/Pro/ODY）",
    "查看燃料費：確認當前代幣的燃料費",
    "點擊「開始遊戲」：系統將自動扣除燃料費",
    "等待火箭飛行：火箭將自動飛行 10 秒",
    "點擊「引爆火箭」：在合適的時機點擊按鈕",
    "查看得分：系統將計算你的得分",
]

for i, step in enumerate(game_steps, 1):
    doc.add_paragraph(f"{i}. {step}")

doc.add_paragraph()

# 遊戲規則
doc.add_heading("三、遊戲規則", 1)

doc.add_heading("3.1 基本規則", 2)

rules = [
    "每 10 次遊戲為一輪",
    "每次遊戲消耗燃料費",
    "每次遊戲單獨結算分數",
    "單次最高分獲得獎勵",
    "各幣種獨立輪次",
]

for rule in rules:
    doc.add_paragraph(rule, style="List Bullet")

doc.add_paragraph()

doc.add_heading("3.2 分數計算", 2)

score_rules = [
    "火箭從底部飛向頂部",
    "目標線隨機出現在畫面中",
    "引爆火箭後，系統計算火箭位置與目標線的距離",
    "距離越近，分數越高",
    "滿分為 1000 分",
    "每偏差 1% 扣除 20 分",
]

for rule in score_rules:
    doc.add_paragraph(rule, style="List Bullet")

doc.add_paragraph()

doc.add_heading("3.3 獎勵機制", 2)

reward_rules = [
    "每輪結束後，系統自動結算獎勵",
    "獎勵歸單次最高分玩家",
    "獎勵為獎池金額的 90%",
    "10% 作為管理費",
    "獎勵自動發送到玩家錢包",
]

for rule in reward_rules:
    doc.add_paragraph(rule, style="List Bullet")

doc.add_paragraph()

# 代幣資訊
doc.add_heading("四、代幣資訊", 1)

token_table = doc.add_table(rows=6, cols=3, style="Table Grid")
token_table.alignment = WD_TABLE_ALIGNMENT.CENTER

token_headers = ["代幣名稱", "合約地址", "燃料費"]
for i, header in enumerate(token_headers):
    token_table.rows[0].cells[i].text = header

token_data = [
    ("ARK", "0xCae117ca6Bc8A341D2E7207F30E180f0e5618B9D", "0.1 ARK"),
    ("USDT", "0x55d398326f99059fF775485246999027B3197955", "1 USDT"),
    ("SAC", "0x7cc151c2Ee1016d7b586fb818759B6ae07719999", "0.1 SAC"),
    ("Pro", "0x8D65744527f55d0b2338350912d5C99A81ddF0e2", "0.1 Pro"),
    ("ODY", "0xe04f8DBe78eF1A5B2CfC99C8c45bd6a3DB6d1913", "0.1 ODY"),
]

for i, (name, address, cost) in enumerate(token_data, 1):
    token_table.rows[i].cells[0].text = name
    token_table.rows[i].cells[1].text = address
    token_table.rows[i].cells[2].text = cost

doc.add_paragraph()

# 注意事項
doc.add_heading("五、注意事項", 1)

cautions = [
    "確保錢包中有足夠的代幣支付燃料費",
    "遊戲過程中請勿關閉頁面",
    "每次遊戲需要兩次交易（開始遊戲 + 提交分數）",
    "網絡擁堵時交易可能延遲",
    "遊戲結果以鏈上數據為準",
    "請勿使用虛假地址或進行作弊行為",
]

for caution in cautions:
    doc.add_paragraph(caution, style="List Bullet")

doc.add_paragraph()

# 常見問題
doc.add_heading("六、常見問題", 1)

faq = [
    ("Q: 如何連接錢包？", "A: 點擊右上角「連接錢包」按鈕，選擇你的錢包並確認連接。"),
    ("Q: 燃料費是多少？", "A: 不同代幣燃料費不同，詳見代幣資訊表格。"),
    ("Q: 如何獲得獎勵？", "A: 每輪結束後，單次最高分玩家自動獲得獎勵。"),
    ("Q: 遊戲結果如何確認？", "A: 可在 BSC 區塊瀏覽器查看交易記錄。"),
    ("Q: 支持哪些錢包？", "A: 支持 TP 錢包、MetaMask 等支持 BSC 網絡的錢包。"),
]

for q, a in faq:
    p = doc.add_paragraph()
    q_run = p.add_run(q)
    q_run.bold = True
    p.add_run("\n" + a)
    doc.add_paragraph()

# 聯繫方式
doc.add_heading("七、聯繫方式", 1)

contact_info = [
    "官方網站：https://rocket-blast-game.vercel.app",
    "合約地址：0xA320B21E0C4786c05Cce4D4bab3F9e7B09A97149",
    "BSC 區塊瀏覽器：https://bscscan.com/address/0xA320B21E0C4786c05Cce4D4bab3F9e7B09A97149",
]

for info in contact_info:
    doc.add_paragraph(info, style="List Bullet")

doc.add_paragraph()

# 免責聲明
doc.add_heading("八、免責聲明", 1)

disclaimer = doc.add_paragraph()
disclaimer.add_run("本遊戲僅供娛樂用途，參與者應自行承擔風險。遊戲開發者不對任何損失負責。請確保遵守當地法律法規。")
disclaimer.runs[0].font.size = Pt(10)
disclaimer.runs[0].font.color.rgb = RGBColor(128, 128, 128)

# 保存文檔
doc.save("/app/workspace/rocket-blast/Rocket_Blast_參與指南與遊戲規則說明.docx")

print("文檔生成成功！")