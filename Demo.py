import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Ridge

X = np.array((1, 2, 3, 4, 5)).reshape(-1, 1)
y = np.array((3, 5, 7, 9, 11))

model = LinearRegression()
model2 = Ridge()
model.fit(X, y)
model2.fit(X, y)

try:
    so_gio = float(input("Nhập số giờ hằng ngày học của bạn: "))
    if 0 <= so_gio <= 24:
      gio_hoc_moi = np.array((so_gio,)).reshape(-1, 1)
      du_doan = np.clip(model.predict(gio_hoc_moi),0,10)
      du_doan2 = np.clip(model2.predict(gio_hoc_moi),0,10)
      print(f"Dự đoán 1 điểm khi học {so_gio} giờ là: {round(du_doan.item(), 1)}")
      print(f"Dự đoán 2 điểm khi học {so_gio} giờ là: {round(du_doan2.item(), 1)}")
    else:
      print("Số giờ học không hợp lệ!")
except ValueError:
    print("Vui lòng nhập một con số hợp lệ!")
