# ==========================================
# HW10 第 1 題：製作自己的廣告成效報表
# 檔案名稱：q1_ad_report.py
# ==========================================

def ad_report(impressions, clicks, target=3.0):
    """
    計算單一廣告的點擊率 (CTR) 並判斷是否達標。
    
    參數:
        impressions (int): 曝光次數
        clicks (int): 點擊次數
        target (float): CTR 達標門檻百分比，預設為 3.0
        
    回傳:
        tuple: (ctr, passed)
               若曝光次數為 0，回傳 (None, False)
    """
    # 曝光次數為 0 時，無法計算 CTR，直接回傳 (None, False)
    if impressions == 0:
        return (None, False)
    
    # 計算點擊率百分比 (保留原始浮點數精度進行比較)
    ctr = (clicks / impressions) * 100
    passed = ctr >= target
    return (ctr, passed)


def main():
    # 一、共同設定：讀取完整學號並拆解末三碼
    student_id = input("請輸入完整學號：").strip().upper()
    tail = student_id[-3:]
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])
    s = a + b + c

    # 依據學號末三碼建立個人廣告數據與門檻
    ads = [
        ("搜尋廣告", 1000 + 100 * a, 30 + 5 * b),
        ("社群廣告", 1200 + 100 * b, 24 + 4 * c),
        ("影音廣告", 0, 0),
    ]
    target = 2.5 + 0.1 * c

    # 印出學號與個人門檻
    print(f"學號：{student_id}")
    print(f"CTR門檻：{target:.2f}%")

    # 逐筆計算並記錄達標廣告數
    passed_count = 0
    for name, impressions, clicks in ads:
        # 使用關鍵字引數 target=target 傳入個人門檻
        ctr, passed = ad_report(impressions, clicks, target=target)
        
        if passed:
            passed_count += 1
            
        # 格式化 CTR 顯示文字
        if ctr is None:
            ctr_display = "無曝光資料"
        else:
            ctr_display = f"{ctr:.2f}%"
            
        print(f"{name}：曝光={impressions}，點擊={clicks}，CTR={ctr_display}，達標={passed}")

    # 印出達標總數與預設測試結果
    print(f"達標廣告數：{passed_count}")
    print(f"預設門檻測試：{ad_report(1000, 30)}")
    print(f"零點擊測試：{ad_report(1000, 0)}")


if __name__ == "__main__":
    main()