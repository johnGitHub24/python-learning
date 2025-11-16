## 自動化新聞摘要系統（MCP + n8n）實作規範

目標：在本機（D:\MCP）以「MCP 方式」與 n8n 工作流整合，定時抓取新聞 → 生成摘要 → 檔案落地（MCP Filesystem）→（可選）Webhook 通知。

### 架構與流程
- n8n 工作流
  1) Cron：排程觸發（例：每 2 小時）
  2) HTTP Request：抓取新聞來源（RSS 或 API）
  3) Code：整理欄位、去重、限制數量（例如只保留最新 10 篇）
  4) Webhook（可選）：外部觸發與查詢接口
  5) （可選）Call Python：透過命令或 Webhook 觸發本地 Python 腳本
- Python 腳本（MCP 友善，可由工作流或 CLI 觸發）
  - `fetch_news.py`：抓取與正規化新聞資料（輸出 JSON）
  - `summarize.py`：使用 LangChain（或本地 fallback）生成摘要（輸出 JSON）
  - `save_and_notify.py`：將摘要存檔至檔案系統（MCP Filesystem 友好路徑），並輸出通知結果（console/檔案）

### 目錄結構（建議放在 D:\MCP\news-summarizer-mcp）
```
news-summarizer-mcp/
├── README.md
├── IMPLEMENTATION_SPEC.md
├── requirements.txt
├── workflows/
│   └── n8n_news_summary.json
└── app/
    ├── config.example.json
    ├── fetch_news.py
    ├── summarize.py
    └── save_and_notify.py
```

### 依賴
- Python 3.10+
- 套件：`requests`, `feedparser`, `tiktoken`（選用）, `langchain`（選用）, `openai` 或其他 LLM Provider（選用）
- n8n（本機或 Docker）

### 變數與設定
- 環境變數（可選）：`OPENAI_API_KEY`（或其他 LLM Provider）
- `app/config.example.json`：
```json
{
  "source": "https://feeds.bbci.co.uk/news/rss.xml",
  "max_items": 10,
  "out_dir": "out",
  "notify": "console"
}
```

### 互動介面
- CLI：每個腳本支援 `--in/--out/--source/--out-dir` 參數
- n8n：
  - 匯入 `workflows/n8n_news_summary.json`
  - 依需要調整 HTTP 節點 URL、Code 節點過濾條件、Webhook 節點公開網址

### 驗收標準
1) 定時（或手動）觸發後，可於 `out/` 看到最新新聞摘要檔（JSON/Markdown）
2) 腳本具備失敗處理（HTTP 超時、重試、空結果）
3) 代碼包含清楚註解，易於擴充（多來源、不同通知渠道）


