"""Kiểm tra tính toàn vẹn Bộ dữ liệu FinLab – CSE703179.
Cách chạy:  python validate.py        (Windows)
            python3 validate.py       (macOS, Linux)
Chương trình chỉ dùng thư viện chuẩn của Python 3.10 trở lên."""
import csv, json, hashlib, sqlite3, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
ok = True
def check(cond, msg):
    global ok
    print(("[ĐẠT]  " if cond else "[LỖI]  ") + msg)
    ok = ok and cond
def rows(name):
    with open(HERE / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))

# 1. Mã băm
for line in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
    h, name = line.split("  ")
    check(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == h, f"Mã băm SHA-256 khớp: {name}")

# 2. Khóa và tham chiếu
cus = rows("customers.csv"); acc = rows("accounts.csv"); mer = rows("merchants.csv"); txn = rows("transactions.csv")
cid = {r["customer_id"] for r in cus}; aid = {r["account_id"] for r in acc}; mid = {r["merchant_id"] for r in mer}
check(len(cid) == len(cus) == 500, "500 khách hàng, mã không trùng")
check(len({r["email"] for r in cus}) == len(cus), "Email khách hàng không trùng")
check(all(r["customer_id"] in cid for r in acc), "Mọi tài khoản thuộc về một khách hàng tồn tại")
check(len(txn) == 12000 and len({r["txn_id"] for r in txn}) == 12000, "12.000 giao dịch, mã không trùng")
check(all(r["account_id"] in aid for r in txn), "Mọi giao dịch tham chiếu tài khoản tồn tại")
check(all((r["merchant_id"] == "" or r["merchant_id"] in mid) for r in txn), "Mã đơn vị chấp nhận thanh toán hợp lệ")
check(all(int(r["so_tien"]) > 0 for r in txn), "Số tiền giao dịch dương")
check(all(r["yeu_cau_sinh_trac"] == ("Có" if r["huong"] == "Chi" and int(r["so_tien"]) > 10_000_000 else "Không") for r in txn),
      "Cờ sinh trắc học đúng ngưỡng trên 10 triệu đồng/giao dịch chi (minh họa QĐ 2345/QĐ-NHNN)")
check([r["thoi_gian"] for r in txn] == sorted(r["thoi_gian"] for r in txn), "Giao dịch sắp xếp theo thời gian")

# 3. JSON
fx = json.loads((HERE / "fx_rates.json").read_text(encoding="utf-8"))
check(all(d[k]["mua"] < d[k]["trung_tam"] < d[k]["ban"] for d in fx["du_lieu"] for k in d if k != "ngay"), "Tỷ giá mô phỏng: giá mua < trung tâm < giá bán")
loans = json.loads((HERE / "loan_products.json").read_text(encoding="utf-8"))
for c in loans["ca_kiem_thu"]:
    P, r, n = c["so_tien_vay"], c["lai_suat_nam"] / 1200, c["so_ky_thang"]
    a = P / n if r == 0 else P * r / (1 - (1 + r) ** -n)
    check(round(a) == c["tra_hang_thang_lam_tron"], f"Ca kiểm thử khoản vay {c['ma_ca']}: trả hằng tháng {round(a):,} đồng".replace(',', '.') + "")

# 4. SQLite
con = sqlite3.connect(HERE / "finlab.sqlite")
check(con.execute("PRAGMA foreign_key_check").fetchall() == [], "SQLite: không vi phạm khóa ngoại")
check(con.execute("SELECT COUNT(*) FROM transactions").fetchone()[0] == 12000, "SQLite: đủ 12.000 giao dịch")
con.close()
print("\nKẾT LUẬN:", "Bộ dữ liệu toàn vẹn." if ok else "Có lỗi, tải lại bộ dữ liệu từ Canvas.")
sys.exit(0 if ok else 1)
