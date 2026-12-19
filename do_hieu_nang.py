"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        ds_list = list(range(n))
        ms_list = timeit.timeit(lambda: [ds_list.pop(0) for _ in range(n)], number=1) * 1000

        q_linked = LinkedQueue()
        for i in range(n):
            q_linked.enqueue(i)
        ms_linked = timeit.timeit(lambda: [q_linked.dequeue() for _ in range(n)], number=1) * 1000

        q_deque = deque(range(n))
        ms_deque = timeit.timeit(lambda: [q_deque.popleft() for _ in range(n)], number=1) * 1000

        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))
    return ket_qua
