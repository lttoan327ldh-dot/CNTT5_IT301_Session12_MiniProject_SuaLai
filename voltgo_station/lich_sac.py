"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []              # biển số theo thứ tự lượt sạc
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, bien_so):
        """Thêm bien_so vào cuối danh sách, ghi ("dat", bien_so).
        Đã có trong danh sách thì báo ValueError("Xe đã có lịch sạc"), không ghi gì."""
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()          # thao tác mới thành công -> mất các thao tác chờ làm lại

    def huy_lich(self, bien_so):
        """Bỏ bien_so khỏi danh sách, ghi ("huy", bien_so, vi_tri), trả True. Không có thì trả False."""
        if bien_so not in self.ds_lich:
            return False               # không đổi gì nên không ghi lịch sử, không xoá _lam_lai
        vi_tri = self.ds_lich.index(bien_so)
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy", bien_so, vi_tri))   # nhớ vị trí để hoàn tác chèn lại đúng chỗ
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả biển số.
        Không có thì trả None."""
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "dat":
            self.ds_lich.remove(thao_tac[1])               # đảo của "đặt" là bỏ biển số đó đi
        else:
            self.ds_lich.insert(thao_tac[2], thao_tac[1])  # đảo của "huỷ" là chèn lại đúng vị trí cũ
        self._lam_lai.push(thao_tac)
        return thao_tac[1]

    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả biển số. Không có thì trả None."""
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
            self.ds_lich.append(thao_tac[1])               # làm lại "đặt": thêm cuối như ban đầu
        else:
            self.ds_lich.pop(thao_tac[2])                  # làm lại "huỷ": bỏ biển số ở vị trí đã ghi
        self._lich_su.push(thao_tac)                       # không xoá _lam_lai: còn làm lại tiếp được
        return thao_tac[1]
