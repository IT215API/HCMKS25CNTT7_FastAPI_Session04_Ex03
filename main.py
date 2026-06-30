"""Báo cáo phân tích
Input của bài toán là gì?
-> GET /products
-> với query parameter: keyword, max_price
Output mong muốn là gì?
-> TH: không truyền query parameter -> trả toàn bộ ds sản phẩm
-> TH: truyền keyword -> trả ds sản phẩm có key word đó, không phân biệt hoa thường
-> TH: truyền max_price -> trả sản phẩm có price <= max_price
-> TH: truyền cả keyword và max_price -> trả sản phẩm đáp ứng cả 2
-> TH: max_price < 0 -> trả về thông báo
Đề xuất giải pháp xử lý bài toán
-> dùng for để duyệt từng sản phẩm
Thiết kế các bước xử lý bài toán 
-> tạo API
-> khai báo products
-> endpoint GET /products
-> nhận query parameter
-> kiểm tra: max_price < 0
-> tạo ds rỗng
-> duyệt từng sp
-> có keyword: so sánh sp với keyword, không phân biệt hoa thường
-> có max_price: so sánh price <= max_price
-> thỏa mãn thì thêm vào ds rỗng
-> trả kết quả
"""

from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(keyword: str = None, max_price: float = None):
    if max_price is not None and max_price < 0:
        return {
            "detail": "max_price không được âm"
        }
    
    products_find_list = []
    for product in products:
        if keyword is not None:
            if keyword.lower() not in product.get("name").lower():
                continue
        if max_price is not None:
            if product.get("price") > max_price:
                continue
        products_find_list.append(product)
    return products_find_list