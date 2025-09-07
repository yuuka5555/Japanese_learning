# Japanese Learning Website

本專案是一個以 Flask 與 MongoDB 為基礎的日文學習測驗網站，提供五十音、課本、以及自訂題庫的練習功能，並支援題目管理與意見回饋。

## 目錄結構

```
main.py
templates/
    build.html
    feedback.html
    index.html
    question.html
    score.html
```

## 主要功能

- **題庫選擇**：支援五十音、課本、自訂單字三種題庫。
- **題目作答**：逐題顯示題目，使用者可輸入答案並切換題目。
- **分數計算**：完成作答後顯示分數、正確率及錯誤題目。
- **自訂題庫管理**：可新增、刪除自訂題庫的題目與答案。
- **意見回饋**：使用者可提交意見，系統會以 Email 傳送至管理者信箱。

## 安裝與執行

1. **安裝依賴套件**
    ```sh
    pip install flask pymongo
    ```

2. **啟動 MongoDB**
    - 請確保本機已安裝並啟動 MongoDB，預設連接 `localhost:27017`。

3. **執行網站**
    ```sh
    python main.py
    ```
    - 預設於 `http://127.0.0.1:5000` 執行。

## 檔案說明

- [`main.py`](main.py)：網站後端主程式，負責路由、資料庫操作、分數計算、Email 發送等。
- [`templates/index.html`](templates/index.html)：首頁，題庫選擇與功能入口。
- [`templates/question.html`](templates/question.html)：題目作答頁面。
- [`templates/score.html`](templates/score.html)：分數與錯誤題目顯示頁面。
- [`templates/build.html`](templates/build.html)：自訂題庫管理頁面。
- [`templates/feedback.html`](templates/feedback.html)：意見回饋頁面。

## 注意事項

- Email 發送功能需填入 Gmail 帳號與密碼，請於 [`main.py`](main.py) 的 `submit_feedback` 路由中設定。
- 題庫資料需預先於 MongoDB 建立 `hiragana`、`textbook`、`custom` 三個 collection，並依格式存放題目與答案。


## 預覽

![](pic/preview0.png)
![](pic/preview1.png)
![](pic/preview2.png)