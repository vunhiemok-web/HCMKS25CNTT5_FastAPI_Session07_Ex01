# Phần 1. Phân tích & Đề xuất đa giải pháp
# 1. Phân tích Input / Output
# Input

# API:

# GET /orders/{order_id}/payment

# Trong đó:

# order_id: kiểu int
# Là id của đơn hàng cần tra cứu.

# Ví dụ:

# GET /orders/1/payment
# Output thành công

# Nếu tồn tại đơn hàng:

# HTTP Status:

# 200 OK

# Response

# {
#     "id":1,
#     "code":"SP001",
#     "payment_status":"PAID",
#     "method":"BANK_TRANSFER"
# }
# Output thất bại

# Nếu không tồn tại:

# 404 Not Found
# {
#     "detail":"Order not found"
# }

# Nếu xảy ra lỗi hệ thống:

# 500 Internal Server Error
# {
#     "detail":"Internal server error"
# }

# Không được trả về Stack Trace.

# 2. Giải pháp 1: Lưu dữ liệu bằng List

# Dữ liệu

# orders = [
#     {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
#     {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
# ]

# Tra cứu

# for order in orders:
#     if order["id"] == order_id:
#         return order

# Hoặc

# order = next(
#     (o for o in orders if o["id"] == order_id),
#     None
# )
# Ưu điểm
# Dễ hiểu
# Phù hợp dữ liệu nhỏ
# Thêm dữ liệu đơn giản
# Nhược điểm
# Phải duyệt toàn bộ danh sách
# Thời gian tìm kiếm O(n)
# Dữ liệu càng lớn càng chậm
# 3. Giải pháp 2: Lưu dữ liệu bằng Dict

# Dữ liệu

# orders = {
#     1: {
#         "id":1,
#         "code":"SP001",
#         "payment_status":"PAID",
#         "method":"BANK_TRANSFER"
#     },
#     2:{
#         "id":2,
#         "code":"SP002",
#         "payment_status":"UNPAID",
#         "method":"NONE"
#     }
# }

# Tra cứu

# order = orders.get(order_id)

# hoặc

# order = orders[order_id]
# Ưu điểm
# Tra cứu cực nhanh
# Không cần duyệt toàn bộ
# Thời gian gần như O(1)
# Nhược điểm
# Tốn bộ nhớ hơn List
# Chỉ phù hợp khi có khóa (key) rõ ràng
# Phần 2. So sánh & Lựa chọn giải pháp
# Tiêu chí	Giải pháp 1: List	Giải pháp 2: Dict
# Tốc độ tìm kiếm	O(n)	O(1)
# Bộ nhớ tiêu hao	Ít hơn	Nhiều hơn
# Độ dễ hiểu	Rất dễ	Dễ
# Khả năng bảo trì	Khó khi dữ liệu lớn	Dễ mở rộng
# Bối cảnh phù hợp	Danh sách nhỏ	Hệ thống dữ liệu lớn
# Kết luận

# Đối với hệ thống thương mại điện tử phát sinh hàng chục nghìn đơn hàng mỗi ngày, việc lưu dữ liệu bằng Dict là lựa chọn tối ưu vì:

# Tra cứu trực tiếp theo order_id.
# Không cần duyệt toàn bộ danh sách.
# Giảm thời gian phản hồi API.
# Phù hợp với hệ thống có lượng dữ liệu lớn.

from fastapi import FastAPI, HTTPException, status

app = FastAPI()

orders = {
    1: {
        "id": 1,
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER"
    },
    2: {
        "id": 2,
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE"
    }
}

@app.get("/orders/{order_id}/payment",status_code = status.HTTP_200_OK)
def get_payment(order_id : int):
    try:
        order = orders.get(order_id)
        
        if order is None:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )
        return{
            "id": order["id"],
            "code": order["code"],
            "payment_status": order["payment_status"],
            "method": order["method"] 
        }
    except Exception:
        raise HTTPException (
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )