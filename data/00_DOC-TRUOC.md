# TH01 – Môi trường, kho Git, quan sát web: bộ dữ liệu của buổi

_Học phần CSE703179 – Thiết kế website ứng dụng trong công nghệ tài chính. Biên soạn: TS. Nguyễn Văn Tánh, Khoa Hệ thống thông tin, Trường Công nghệ thông tin, Đại học Phenikaa. Dữ liệu mô phỏng._

## Mục đích

Chép toàn bộ thư mục data vào finlab-wallet/data, chạy validate.py; chọn 5 trang trong urls_khao_sat.csv để quan sát bằng DevTools.

## Tệp trong thư mục data

| Tệp | Kích thước |
|---|---:|
| `README.md` | 5.826 byte |
| `SHA256SUMS.txt` | 1.143 byte |
| `accounts.csv` | 49.251 byte |
| `customers.csv` | 71.405 byte |
| `customers_form_test.csv` | 1.460 byte |
| `finlab.sqlite` | 2.936.832 byte |
| `fx_rates.json` | 130.002 byte |
| `loan_products.json` | 2.361 byte |
| `merchants.csv` | 8.089 byte |
| `portfolio.csv` | 8.397 byte |
| `prices.csv` | 36.603 byte |
| `products.json` | 2.012 byte |
| `schema.sqlite.sql` | 1.693 byte |
| `securities.csv` | 165 byte |
| `transactions.csv` | 1.277.408 byte |
| `urls_khao_sat.csv` | 1.621 byte |
| `validate.py` | 3.247 byte |

## Cách đưa vào dự án

1. Giải nén tệp zip của buổi vào một thư mục tạm (Windows: chuột phải > Extract All...; macOS: nháy đúp; Ubuntu: chuột phải > Extract).
2. Chép các tệp trong thư mục data vào finlab-wallet/data (chọn Replace/Thay thế nếu được hỏi).
3. Nếu gói có thư mục tools: chép các tệp trong đó vào finlab-wallet/tools (công cụ kiểm tra do giảng viên cung cấp, sinh viên không cần viết).
4. Mở terminal trong VS Code (Terminal > New Terminal), chạy `python data/validate.py` (macOS, Ubuntu: `python3 data/validate.py` nếu chưa kích hoạt .venv). Mọi dòng phải có nhãn [ĐẠT].

## Xem dữ liệu bằng Excel

- Mở tệp .xlsx trong thư mục XEM-BANG-EXCEL bằng Excel (nháy đúp). Không mở tệp .csv trực tiếp bằng Excel nếu thấy lỗi dấu tiếng Việt.
- Nếu cần mở .csv trong Excel: Data > Get Data > From File > From Text/CSV, chọn File Origin = 65001: Unicode (UTF-8), Delimiter = Comma, nhấn Load.
- Trên macOS dùng Numbers hoặc Excel for Mac với cùng thao tác (File > Import).
- Trên Ubuntu dùng LibreOffice Calc: mở tệp .xlsx trực tiếp; với tệp .csv chọn Character set = Unicode (UTF-8), Separator = Comma.

## Kết quả mong đợi

Xem tệp KET-QUA-MONG-DOI.md. Số liệu trong tệp được tạo bằng cách chạy thật trên mã tham chiếu.
