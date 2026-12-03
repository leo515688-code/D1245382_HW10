# ==========================================
# HW10 第 3 題：遞迴計算個人活動的累計廣告費
# 檔案名稱：q3_campaign_recursion.py
# ==========================================

def cumulative_spend(daily_spend, n):
    """
    使用遞迴計算前 n 天的累計廣告花費。
    
    參數:
        daily_spend (list): 每日廣告費用整數串列
        n (int): 欲計算的前 n 天 (0 <= n <= len(daily_spend))
        
    回傳:
        int: 前 n 天的總花費金額
    """
    # 遞迴停止條件 (Base Case)：前 0 天花費為 0 元
    if n == 0:
        return 0
    
    # 遞迴步驟 (Recursive Step)：前 n-1 天累計花費 + 第 n 天花費 (索引為 n-1)
    return cumulative_spend(daily_spend, n - 1) + daily_spend[n - 1]


def main():
    # 一、共同設定：讀取完整學號並拆解末三碼
    student_id = input("請輸入完整學號：").strip().upper()
    tail = student_id[-3:]
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])
    s = a + b + c

    # 建立五天每日費用與指定查詢天數 n
    daily_spend = [100 + 10 * a, 150 + 10 * b, 0, 200 + 10 * c, 50 + 10 * s]
    n = 3 + c % 3

    # 印出基本資訊與指定天數累計
    print(f"學號：{student_id}")
    print(f"每日費用：{daily_spend}")
    print(f"指定n：{n}")
    print(f"指定前{n}天累計：{cumulative_spend(daily_spend, n)}元")

    # 依序印出前 0 至 5 天的累計費用
    for day in range(6):
        print(f"前{day}天：{cumulative_spend(daily_spend, day)}元")

    # 測試空資料邊界情況
    print(f"空資料：{cumulative_spend([], 0)}元")


if __name__ == "__main__":
    main()