# 🤖 Azure OpenAI Python SDK 實戰範例集

本專案包含兩個 Python 腳本，示範如何使用 **Azure OpenAI SDK (Preview)** 來實作「具備記憶的連續對話」以及「多模態影像辨識」功能。

專案重點在於示範 **GPT-4o Mini** 模型在不同場景下的應用，以及如何安全地管理 API 金鑰。

## 📂 檔案功能介紹

本專案包含兩個主要執行檔，分別對應不同的 AI 能力：

### 1. `app.py` - 具備上下文記憶的對話
展示如何不需手動傳送完整的歷史訊息，就能讓 AI「記得」上一句話。
- **功能**：詢問台北景點，並接著追問「這些地點」的美食。
- **技術亮點**：使用 `previous_response_id` 進行狀態管理 (Stateful Conversation)，節省 Token 並簡化程式邏輯。

### 2. `app-image.py` - 多模態視覺辨識 (Multimodal)
展示 AI 如何同時閱讀文字與查看圖片，並進行創意發想。
- **功能**：讀取一張網路圖片與一張本地圖片 (`dog.jpg`)，要求 AI 為圖片中的動物分配「公司職位」與「工作內容」。
- **技術亮點**：
    - 支援 **網路圖片 URL** 直接讀取。
    - 實作 **本地圖片轉 Base64** 編碼處理。
    - 混合輸入 (文字 + 多張圖片) 的 Prompt 技巧。

## 🛠️ 環境需求

- Python 3.8+
- Azure OpenAI Service 帳號
- 已部署支援 Vision 的模型 (推薦 `gpt-4o-mini` 或 `gpt-4o`)
- **注意**：執行 `app-image.py` 前，請確保專案目錄下有一張名為 `dog.jpg` 的圖片。

## 📦 安裝說明

1. **Clone 專案**
   ```bash
   git clone [您的 GitHub 專案網址]
   cd [專案資料夾名稱]