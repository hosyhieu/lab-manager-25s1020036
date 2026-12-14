
# ==========================================
# 1. THIẾT LẬP MỨC PHẠT
# ==========================================

MSSV = "25S1020036"  

MUC_PHAT = 1000 * (int(MSSV[-1]) + 1)


# ==========================================
# 2. DANH SÁCH THIẾT BỊ
# ==========================================

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


# ==========================================
# 3. TÍNH NĂNG 1: MƯỢN THIẾT BỊ
# ==========================================

def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:

            # Thiết bị đã có người mượn
            if tb["nguoi_muon"] is not None:
                return False

            # Lưu thông tin người mượn
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay

            return True

    # Không tìm thấy thiết bị
    return False


# ==========================================
# 4. TÍNH NĂNG 2: XEM THIẾT BỊ ĐANG MƯỢN
# ==========================================

def xem_dang_muon():
    dem = 0

    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:

            print(
                tb["ma"],
                tb["ten"],
                tb["nguoi_muon"],
                tb["so_ngay"]
            )

            dem += 1

    return dem


# ==========================================
# 5. TÍNH NĂNG 3: TRẢ THIẾT BỊ
# ==========================================

def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:

            # Thiết bị chưa được mượn
            if tb["nguoi_muon"] is None:
                return -1

            # Tính số ngày quá hạn
            qua_han = so_ngay_giu - tb["so_ngay"]

            # Tính tiền phạt
            if qua_han > 0:
                tien_phat = qua_han * MUC_PHAT
            else:
                tien_phat = 0

            # Cập nhật trạng thái sau khi trả
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0

            return tien_phat

    # Không tìm thấy thiết bị
    return -1


# ==========================================
# 6. CHƯƠNG TRÌNH CHÍNH
# ==========================================

if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
