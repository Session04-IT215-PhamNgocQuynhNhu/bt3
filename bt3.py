from fastapi import FastAPI, HTTPException

app = FastAPI(title="Note Management API")

# Danh sách ghi chú giả lập ban đầu
notes = [
    {"id": 1, "content": "Học lập trình FastAPI cơ bản"},
    {"id": 2, "content": "Đi chợ mua đồ ăn tối"},
    {"id": 3, "content": "Chuẩn bị slide thuyết trình slide bấn hàng"}
]

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    # 1. Tìm ghi chú tương ứng trong danh sách
    note_to_delete = None
    for note in notes:
        if note["id"] == note_id:
            note_to_delete = note
            break
            

    if note_to_delete is None:
        raise HTTPException(status_code=404, detail=f"Ghi chú với ID {note_id} không tồn tại")
        
    notes.remove(note_to_delete)
    
  
    return {
        "message": "Xóa ghi chú thành công",
        "deleted_note": note_to_delete
    }