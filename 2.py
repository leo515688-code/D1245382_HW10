# ==========================================
# HW10 第 2 題：整理兩場電子報活動的個人優惠碼
# 檔案名稱：q2_coupon_codes.py
# ==========================================

def collect_codes(raw_codes, saved=None):
    """
    清理原始優惠碼並與既有優惠碼合併去重。
    
    參數:
        raw_codes (list): 原始優惠碼字串串列
        saved (list, optional): 已保存的優惠碼串列，預設為 None
        
    回傳:
        list: 合併且不重複的新優惠碼串列，保留首次出現順序
    """
    # 若未傳入 saved，建立新的空串列；若有傳入，建立副本避免修改原串列
    if saved is None:
        result = []
    else:
        result = list(saved)
        
    # 逐筆清理 raw_codes 並加入不重複的有效代碼
    for code in raw_codes:
        cleaned = code.strip().upper()
        # 略過空字串，且只加入尚未存在於 result 中的代碼
        if cleaned != "" and cleaned not in result:
            result.append(cleaned)
            
    return result


def main():
    # 一、共同設定：讀取完整學號並取得末三碼
    student_id = input("請輸入完整學號：").strip().upper()
    tail = student_id[-3:]
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])
    s = a + b + c

    # 依據學號末三碼建立活動資料
    saved = ["BASE"]
    raw_a = [" welcome" + tail + " ", "vip" + tail, "", "WELCOME" + tail, "   "]
    raw_b = [" new" + tail + " ", " welcome" + tail + " "]

    # 依序呼叫函式整理兩場活動優惠碼
    activity_a = collect_codes(raw_a, saved=saved)
    activity_b = collect_codes(raw_b)

    # 輸出結果與原始資料確認未被修改
    print(f"學號：{student_id}")
    print(f"活動A：{activity_a}")
    print(f"活動B：{activity_b}")
    print(f"原始saved：{saved}")
    print(f"原始raw_a：{raw_a}")
    print(f"空資料：{collect_codes([])}")


if __name__ == "__main__":
    main()