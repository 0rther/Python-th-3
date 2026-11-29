# Dự Đoán Điểm Theo Số Giờ Học (Linear Regression)

Một chương trình Python gọn nhẹ minh họa cách sử dụng mô hình **Hồi quy tuyến tính (Linear Regression)** với `numpy` và `scikit-learn` để dự đoán điểm số dựa trên số giờ học mỗi ngày.

## Tổng quan
- **Mô hình:** `sklearn.linear_model.LinearRegression`
- **Dữ liệu huấn luyện hiện tại:** Bộ dữ liệu mẫu nhỏ tuân theo quy luật tuyến tính (`1 -> 3`, `2 -> 5`, `3 -> 7`, `4 -> 9`, `5 -> 11`).
- **Đầu ra:** Điểm dự đoán được làm tròn 1 chữ số thập phân và giới hạn trong thang điểm `0` – `10`.

> **Lưu ý:** Dữ liệu hiện tại chỉ mang tính chất minh họa/học tập, chưa phản ánh dữ liệu học tập thực tế.

## Cài đặt thư viện
Đảm bảo bạn đã cài đặt Python và các thư viện sau:

```bash
pip install numpy scikit-learn
```

## Cách chạy
Chạy file mã nguồn (ví dụ `Demo.py`):

```bash
python Demo.py
```

Ví dụ khi chạy:

```text
Nhập số giờ hằng ngày học của bạn: 3.5
Dự đoán điểm khi học 3.5 giờ là: 8.0
```

## Hướng phát triển thêm
- Thay dữ liệu cứng bằng bộ dữ liệu thực tế (ví dụ đọc từ file `.csv`).
- Tách dữ liệu thành tập huấn luyện (`train`) và tập kiểm tra (`test`) để đánh giá độ chính xác.
- Vẽ biểu đồ đường hồi quy và các điểm dữ liệu bằng `matplotlib`.
