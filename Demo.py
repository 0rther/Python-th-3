import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array((1, 2, 3, 4, 5)).reshape(-1, 1)
y = np.array((3, 5, 7, 9, 11))

model = LinearRegression()
model.fit(X, y)

try:
    so_gio = float(input("Nhập số giờ hằng ngày học của bạn: "))
    gio_hoc_moi = np.array((so_gio,)).reshape(-1, 1)
    du_doan = np.clip(model.predict(gio_hoc_moi),0,10)
    if 0 <= so_gio <= 24:
      print(f"Dự đoán điểm khi học {so_gio} giờ là: {round(du_doan.item(), 1)}")
    else:
      print("Số giờ học không hợp lệ!")
except ValueError:
    print("Vui lòng nhập một con số hợp lệ!")
