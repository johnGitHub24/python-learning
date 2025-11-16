## 專案 2：自動化新聞摘要系統（週 3：n8n 自動化工作流）

目標：以 n8n 建立自動化流程，定時抓取新聞 → 產生摘要 → 存檔 → 通知。

### 工作流節點
- Cron：排程（例：每 2 小時）
- HTTP Request：抓取新聞來源（RSS 或 API）
- Code：整理欄位、去重、過濾
- Webhook（可選）：對外提供觸發與查詢介面
- LangChain（可選）：以 LLM 生成摘要（若未安裝則用本地 fallback）

### 目錄
```
projects/news_summarizer/
├── README.md
├── requirements.txt
├── workflows/
│   └── n8n_news_summary.json
└── app/
    ├── config.example.json
    ├── fetch_news.py
    ├── summarize.py
    └── save_and_notify.py
```

### 安裝
```bash
cd projects/news_summarizer
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

若要啟用 LangChain 生成摘要，請自行設定對應的 LLM Provider API Key（如 OPENAI_API_KEY）。

### 本地測試（不依賴 n8n）
```bash
python app/fetch_news.py --source "https://feeds.bbci.co.uk/news/rss.xml" --out news.json
python app/summarize.py --in news.json --out summary.json
python app/save_and_notify.py --in summary.json --out-dir out --notify console
```

### 匯入 n8n 工作流
1. 開啟 n8n → Import → 匯入 `workflows/n8n_news_summary.json`
2. 在 HTTP Request 節點調整新聞來源 URL
3. 若使用 Webhook，發布後記下 webhook URL
4. 啟用 Workflow（Enable）

### 設計重點
- 去重：以連結或標題做簡單去重
- 項目限制：避免摘要超量，可只取最新 N 篇
- 失敗重試：HTTP Request 設定超時與重試
- 可觀察性：在 Code 節點與 Python 腳本中加入必要 log

### 延伸
- 儲存到 SQLite / S3 / GCS
- 推送到 Slack / Email / Teams
- 多來源聚合與分類


