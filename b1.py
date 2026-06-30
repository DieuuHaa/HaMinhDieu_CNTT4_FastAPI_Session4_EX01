# 1
# vì endpoint đang được khai báo là "/products/product_id". FastAPI sẽ hiểu product_id là một phần cố định của URL, thay vì một Path Parameter, nên đường dẫn /products/1 sẽ không khớp với endpoint này
# @app.get("/products/product_id")
# vì product_id không được đặt trong cặp dấu ngoặc nhọn {}. Do đó, FastAPI coi đây là một chuỗi cố định trong URL chứ không phải là một tham số động
# @app.get("/products/{product_id}")
# vì product_id được khai báo với kiểu dữ liệu int, trong khi "abc" không thể chuyển đổi thành số nguyên, nên FastAPI sẽ trả về lỗi xác thực dữ liệu

# 2
from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {
        "message": "Không tìm thấy sản phẩm"
    }