"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break

        if chon == "0":
            print("Tạm biệt!")
            break
        elif chon == "1":
            try:
                bs = input("Biển số: ")
                pin = input("Mức pin (%): ")
                loai, bs_chuan = tram.xe_den(bs, pin)
                ten_hang = "ưu tiên" if loai == "uu_tien" else "thường"
                print(f"Đã xếp {bs_chuan} vào hàng {ten_hang}.")
            except Exception as e:
                print(f"Lỗi: {e}")
        elif chon == "2":
            bs = tram.goi_xe()
            if bs is None:
                print("Không có xe nào đang chờ.")
            else:
                print(f"Mời xe {bs} vào trụ sạc.")
        elif chon == "3":
            bs = input("Biển số rời hàng: ")
            bs_chuan = chuan_hoa_bien_so(bs)
            if tram.roi_hang(bs_chuan):
                print(f"Xe {bs_chuan} đã rời hàng chờ.")
            else:
                print(f"Không tìm thấy xe {bs_chuan} trong hàng chờ.")
        elif chon == "4":
            uu_tien = tram.hang_uu_tien.to_list()
            thuong = tram.hang_thuong.to_list()
            print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
            print(f"Thường ({len(thuong)}): {noi(thuong)}")
            print(f"Vừa gọi ({len(tram.vua_goi)}): {noi(tram.vua_goi)}")
        elif chon == "5":
            try:
                bs = chuan_hoa_bien_so(input("Biển số đặt lịch: "))
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
            except Exception as e:
                print(f"Lỗi: {e}")
        elif chon == "6":
            bs = chuan_hoa_bien_so(input("Biển số huỷ lịch: "))
            if lich.huy_lich(bs):
                print(f"Đã huỷ lịch cho {bs}.")
            else:
                print(f"Không tìm thấy xe {bs} trong lịch sạc.")
        elif chon == "7":
            bs = lich.hoan_tac()
            if bs is None:
                print("Không có thao tác nào để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chon == "8":
            bs = lich.lam_lai()
            if bs is None:
                print("Không có thao tác nào để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chon == "9":
            try:
                kwh = int(input("Số kWh: ").strip())
                if kwh < 0:
                    raise ValueError("Số kWh phải >= 0")
                tien = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien)}")
            except Exception as e:
                print(f"Lỗi: {e}")
        elif chon == "10":
            cac_n = [5000, 10000, 20000, 40000]
            print(f"{'n':>8} | {'list.pop(0) (ms)':>16} | {'LinkedQueue (ms)':>16} | {'deque (ms)':>12}")
            print("-" * 62)
            for n, ms_list, ms_linked, ms_deque in do_goi_het(cac_n):
                print(f"{n:>8} | {ms_list:>16.1f} | {ms_linked:>16.1f} | {ms_deque:>12.1f}")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        print()


if __name__ == "__main__":
    main()
