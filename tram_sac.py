"""Phần 2 (AI-1): quản lý hàng chờ trạm sạc VoltGo."""
from ctdl import LinkedQueue


def chuan_hoa_bien_so(bien_so):
    """Chuẩn hoá biển số: bỏ khoảng trắng thừa và viết hoa."""
    return str(bien_so).strip().upper()


class TramSac:
    """Quản lý hai hàng chờ: ưu tiên (pin < 20%) và thường (pin >= 20%).
    Gọi xe luân phiên tối đa 2 xe ưu tiên rồi đến 1 xe thường nếu cả hai hàng đều có xe."""

    def __init__(self, nguong_uu_tien=20, ty_le_uu_tien=2):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.nguong_uu_tien = nguong_uu_tien
        self.ty_le_uu_tien = ty_le_uu_tien
        self._uu_tien_lien_tiep = 0
        self.vua_goi = []  # tối đa 5 xe vừa gọi gần nhất

    def xe_den(self, bien_so, muc_pin):
        """Xếp xe vào hàng ưu tiên (pin < 20) hoặc hàng thường (pin >= 20).
        Trả về tuple (loai_hang, bien_so_da_chuan_hoa)."""
        bs = chuan_hoa_bien_so(bien_so)
        if not bs:
            raise ValueError("Biển số không được để trống")
        pin = float(muc_pin)
        if pin < 0 or pin > 100:
            raise ValueError("Mức pin phải từ 0 đến 100")

        if pin < self.nguong_uu_tien:
            self.hang_uu_tien.enqueue(bs)
            return ("uu_tien", bs)
        self.hang_thuong.enqueue(bs)
        return ("thuong", bs)

    def goi_xe(self):
        """Gọi xe tiếp theo vào trụ sạc theo quy tắc luân phiên ưu tiên/thường.
        Trả về biển số xe hoặc None nếu cả hai hàng đều trống."""
        uu_tien_co = not self.hang_uu_tien.is_empty()
        thuong_co = not self.hang_thuong.is_empty()

        if not uu_tien_co and not thuong_co:
            return None

        if uu_tien_co and (not thuong_co or self._uu_tien_lien_tiep < self.ty_le_uu_tien):
            bs = self.hang_uu_tien.dequeue()
            self._uu_tien_lien_tiep += 1
        else:
            bs = self.hang_thuong.dequeue()
            self._uu_tien_lien_tiep = 0

        self.vua_goi.append(bs)
        if len(self.vua_goi) > 5:
            self.vua_goi.pop(0)
        return bs

    def roi_hang(self, bien_so):
        """Cho xe rời khỏi hàng chờ (ưu tiên hoặc thường). Trả True nếu tìm thấy."""
        bs = chuan_hoa_bien_so(bien_so)
        if self.hang_uu_tien.roi_hang(bs):
            return True
        return self.hang_thuong.roi_hang(bs)
