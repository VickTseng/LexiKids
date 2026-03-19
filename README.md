# 生字學習系統

小學生生字學習 Web 系統：前端 React + TypeScript（Vite），後端 FastAPI。

## 設計說明

- **主色**：#FFCF56（溫暖黃）
- **輔助色**：#4ECDC4（薄荷綠）
- **字體**：標題使用楷書風格（Noto Serif TC / 標楷體），利於學童認字
- **介面**：卡片式（shadow-lg、rounded-2xl），圖片 hover 時輕微放大（scale 1.05）

## 快速開始

### 使用 Docker Compose（推薦）

在專案根目錄執行：

```bash
docker compose up -d --build
```

- 前端（含 Nginx）：<http://localhost>（port 80）
- 後端 API 文件：<http://localhost:8000/docs>

停止並移除容器：`docker compose down`。

---

### 本地開發

#### 1. 後端（FastAPI）

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API 文件：<http://127.0.0.1:8000/docs>

#### 2. 前端（React + Vite）

```bash
cd frontend
npm install
npm run dev
```

瀏覽 <http://localhost:5173>，前端會透過 Vite proxy 呼叫後端 `/api`。

#### 3. 使用方式

- 頂部輸入生字（例如：勇敢、認真、友愛、快樂、太陽）後按「學習去！」。
- 不輸入直接按「學習去！」會顯示預設生字「勇敢」。
- 「唸給我聽」使用瀏覽器語音合成（zh-TW）朗讀生字與老師說內容。

## 專案結構

```
SentenceLearning/
├── backend/
│   ├── app/
│   │   ├── api/character.py   # 生字 API
│   │   ├── core/config.py
│   │   └── models/character.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── api/client.ts
│   │   └── types/character.ts
│   ├── Dockerfile
│   ├── nginx.conf              # 生產環境將 /api 轉發至後端
│   └── package.json
├── docker-compose.yml
└── README.md
```

## 擴充建議

- 生字本、畫圖功能：可接後端儲存或 localStorage。
- 更多生字：在 `backend/app/api/character.py` 的 `CHARACTER_DATA` 新增詞條，或改為讀取資料庫/JSON。
