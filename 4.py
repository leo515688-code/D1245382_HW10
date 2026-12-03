# ==========================================
# HW10 第 4 題：清理素材點擊資料並產生排名
# 檔案名稱：q4_click_pipeline.py
# ==========================================

def select_clicks(raw_clicks, min_clicks=10):
    """
    使用高階函式管線清理點擊資料，並篩選出達標紀錄。
    
    參數:
        raw_clicks (list): 原始點擊字串串列
        min_clicks (int): 合格點擊門檻，預設為 10
        
    回傳:
        tuple: (numbers, qualified)
               numbers 為清理後的整數串列
               qualified 為大於等於 min_clicks 的整數串列
    """
    # 1. 去掉每筆文字頭尾空白 -> 2. 過濾空字串 -> 3. 轉為整數並存成 list
    stripped_iter = map(lambda item: item.strip(), raw_clicks)
    non_empty_iter = filter(None, stripped_iter)
    numbers = list(map(int, non_empty_iter))
    
    # 4. 篩選出大於或等於 min_clicks 的項目並存成 list
    qualified = list(filter(lambda num: num >= min_clicks, numbers))
    
    return (numbers, qualified)


def main():
    # 一、共同設定：讀取完整學號並拆解末三碼
    student_id = input("請輸入完整學號：").strip().upper()
    tail = student_id[-3:]
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])
    s = a + b + c

    # 建立原始點擊資料與個人門檻
    raw_clicks = [
        str(10 + a), "0", "", " " + str(5 + b) + " ",
        "   ", str(15 + c), str(5 + b)
    ]
    min_clicks = 5 + b

    # 呼叫函式進行資料清理與篩選
    numbers, qualified = select_clicks(raw_clicks, min_clicks=min_clicks)

    # 印出清理與合格摘要
    print(f"學號：{student_id}")
    print(f"點擊門檻：{min_clicks}")
    print(f"清理結果：{numbers}")
    print(f"合格結果：{qualified}")
    print(f"合格筆數：{len(qualified)}")
    print(f"合格合計：{sum(qualified)}")

    # 由大到小排序並使用 enumerate 產生名次
    ranked_clicks = sorted(qualified, reverse=True)
    for rank, count in enumerate(ranked_clicks, start=1):
        print(f"第{rank}名：{count}次")

    # 測試門檻 100 的情況
    _, qualified_100 = select_clicks(raw_clicks, min_clicks=100)
    print(f"門檻100合格結果：{qualified_100}")
    print(f"門檻100合格筆數：{len(qualified_100)}")
    print(f"門檻100合格合計：{sum(qualified_100)}")
    if len(qualified_100) == 0:
        print("無符合門檻的素材")


if __name__ == "__main__":
    main()