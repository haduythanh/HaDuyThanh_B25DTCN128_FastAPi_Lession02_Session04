"""
    Endpoint hiện tại có Path Parameter không? => có
    Path Parameter trong bài này là gì? => {status}
    Khi gọi /orders/status/pending, biến status nhận giá trị gì? => trạng thái chờ
    Vì sao API hiện tại trả về sai dữ liệu? => vì thiếu duyệt qua
    Dòng code nào đang khiến API bỏ qua giá trị status? => dòng 18
"""

from fastapi import FastAPI, Path
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
async def get_orders_by_status(status: str):
    lst = []
    for i in orders:
        if i["status"] == status:
            lst.append(i)
    if len(lst) > 0:
        return lst
    else:
        return {"message" : "Khong tim thay"}