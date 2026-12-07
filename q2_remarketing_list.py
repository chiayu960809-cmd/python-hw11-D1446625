# 作業編號：HW11
# 姓名：林佳妤
# 學號：D1446625

# 共用學號輸入設定
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 第二題原始資料
BUDGET = 100 + S
MAX_SENDS = 3

candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1, "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1, "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0, "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1, "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0, "unsubscribed": False},
]

print("預算", BUDGET, "人數上限", MAX_SENDS)
for number, person in enumerate(candidates, start=1):
    print(number, person)

# 測試一
print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)

remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    i += 1
    checked += 1

    if person["id"] in sent_ids:
        print(person["id"], "重複", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    if person["unsubscribed"] == True:
        print(person["id"], "已退訂", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    if person["cost"] > remaining:
        print(person["id"], "預算不足", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    remaining -= person["cost"]
    sent_ids.append(person["id"])
    print(person["id"], "已發送", "剩餘預算:", remaining, "成功人數:", len(sent_ids))

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining)
print("剩餘預算:", remaining)
print("已檢查筆數:", checked)
print("未檢查筆數:", len(candidates) - checked)

# 測試二
MAX_SENDS = 4
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)

remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    i += 1
    checked += 1

    if person["id"] in sent_ids:
        print(person["id"], "重複", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    if person["unsubscribed"] == True:
        print(person["id"], "已退訂", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    if person["cost"] > remaining:
        print(person["id"], "預算不足", "剩餘預算:", remaining, "成功人數:", len(sent_ids))
        continue

    remaining -= person["cost"]
    sent_ids.append(person["id"])
    print(person["id"], "已發送", "剩餘預算:", remaining, "成功人數:", len(sent_ids))

print("成功ID清單:", sent_ids)
print("總花費:", BUDGET - remaining)
print("剩餘預算:", remaining)
print("已檢查筆數:", checked)
print("未檢查筆數:", len(candidates) - checked)
