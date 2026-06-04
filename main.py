product_info = ("SP001", "Áo polo nam", "Size L", 299000)

new_product_info = (product_info[0], product_info[1], product_info[2], 279000)

product_code = new_product_info[0]
# Lấy tên sản phẩm
product_name = new_product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(new_product_info)

# Cập nhật giá bán
product_cost = new_product_info[3]


print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", new_product_info)

# product_info  ban đầu có 4 phần tử
# phần tử sp001 đang nằm ở vị trí 0
# dòng đó sai là vì nó lấy tên sp chứ k phải mã