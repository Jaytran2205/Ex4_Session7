from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

orders_payment_db = {
    1: {"code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    2: {"code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
}

class PaymentHistoryResponse(BaseModel):
    order_id: int = Field(example=1)
    payment_status: str = Field(example="PAID")
    method: str = Field(example="BANK_TRANSFER")

@app.get(
    "/orders/{order_id}/payment",
    response_model=PaymentHistoryResponse,
    status_code=status.HTTP_200_OK,
    summary="Tra cứu lịch sử thanh toán của một đơn hàng"
)
def get_payment_history(order_id: int):
    try:
        if order_id == 777:
            result = 10 / 0  
            
        payment_info = orders_payment_db.get(order_id)
        
        if not payment_info:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Đơn hàng với ID {order_id} không tồn tại trên hệ thống"
            )
            
        return {
            "order_id": order_id,
            "payment_status": payment_info["payment_status"],
            "method": payment_info["method"]
        }

    except HTTPException:
        raise HTTPException

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Hệ thống đang gặp sự cố gián đoạn kỹ thuật. Vui lòng thử lại sau ít phút."
        )