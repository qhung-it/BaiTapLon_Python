'''Phân tích hiệu quả kinh doanh và tối ưu hóa lợi nhuận tại chuỗi cửa hàng bán lẻ Superstore bằng ngôn ngữ Python'''
import pandas as pd
import matplotlib.pyplot as plt

# 2.1 Tiền xử lí dữ liệu
df = pd.read_csv('Sample - Superstore.csv', sep=',', encoding='latin1')

print("   Thông tin tập dữ liệu    ")
print(df.info())

print("\n    Kiểm tra giá trị thiếu    ")
print(df.isnull().sum())

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print("\nKiểm tra lại kiểu dữ liệu sau khi chuyển đổi")
print(df[['Order Date', 'Ship Date']].dtypes)

# 2.2 Phân tích doanh thu và lợi nhuận theo khu vực 
PhanTichTheoKV = df.groupby('Region')[['Sales', 'Profit']].sum()

PhanTichTheoKV.plot(kind='bar', figsize=(10, 6),color=['#FF0000', "#38D758"], edgecolor='black')
plt.title('Biểu đồ cột thể hiện doanh thu và lợi nhuận theo khu vực ở Mỹ', fontsize=14)
plt.xlabel('Khu vực', fontsize=12)
plt.ylabel('Giá trị ($)', rotation=0, labelpad=40, fontsize=12)
plt.xticks(rotation=0)
plt.legend(['Doanh thu', 'Lợi nhuận'])
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

print('\n   Thống kê dữ liệu doanh thu và lợi nhuận theo khu vực   ')
print(PhanTichTheoKV)

# 2.3 Phân tích doanh thu và lợi nhuận theo danh mục sản phẩm 
PhanTichTheoDM = df.groupby('Category')[['Sales', 'Profit']].sum()

PhanTichTheoDM.plot(kind='bar', figsize=(10, 6),color=['#FF0000', "#38D758"], edgecolor='black')
plt.title('Biểu đồ cột thể hiện doanh thu và lợi nhuận theo danh mục sản phẩm', fontsize=14)
plt.xlabel('Danh mục', fontsize=12, labelpad=10)
plt.ylabel('Giá trị ($)', rotation=0, labelpad=40, fontsize=12)
plt.xticks(rotation=0)
plt.legend(['Doanh thu', 'Lợi nhuận'])
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

print('\n   Thống kê dữ liệu doanh thu và lợi nhuận theo danh mục   ')
print(PhanTichTheoDM)

# 2.4 Phân tích hành vi sử dụng phương thức vận chuyển của khách hàng
HanhVi = df['Ship Mode'].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(HanhVi, labels=HanhVi.index, autopct='%1.1f%%', startangle=180, colors=["#F15047", "#60F46A", "#54DCF4", "#DDEE7D"])
plt.title('Biểu đồ tròn thể hiện tỉ lệ các phương thức vận chuyển')
plt.tight_layout()
plt.show()

print('\n   Thống kê dữ liệu hành vi sử dụng phương thức vận chuyển   ')
print(HanhVi)

