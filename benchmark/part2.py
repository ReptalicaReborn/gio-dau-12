"""Giỗ Đầu 12, part 2: items 05-08 (standard Vietnamese).

05, 06: reconstructing money records with missing data and coupled constraints.
07, 08: coupled positional/spatial testimony and counterfactuals.
06 and 08 have no valid world: solve() returns [] for them.
Stdlib only, no network. Run `python3 part2.py` to print solve().
"""

from itertools import permutations, product

items = {
    "05": (
        "Chị Hà giữ tài khoản quỹ giỗ ông nội của bốn anh chị em. Đầu tháng số dư là "
        "1.250.000đ. Sao kê trong tháng có đúng 7 giao dịch, lần lượt theo thứ tự:\n"
        "1) Anh Sơn chuyển vào S đồng.\n"
        "2) Chi đặt đồ lễ 2.X40.000đ (X là một chữ số bị nhòe, từ 0 đến 9).\n"
        "3) Anh Long chuyển vào L đồng.\n"
        "4) Một giao dịch 600.000đ ghi nội dung \"ban ghe\", không rõ là tiền vào hay tiền ra.\n"
        "5) Trả tiền cỗ: m mâm, đơn giá 650.000đ một mâm (m là số nguyên từ 4 đến 8); nếu đặt "
        "từ 7 mâm trở lên thì được nhà hàng bớt 250.000đ trên tổng tiền cỗ.\n"
        "6) Chị Mai chuyển vào M đồng.\n"
        "7) Chi hoa quả và phí 880.000đ.\n"
        "Biết thêm: S, L, M đôi một khác nhau, đều là bội của 500.000đ trong đoạn từ "
        "1.000.000đ đến 4.000.000đ, và anh Sơn góp nhiều hơn anh Long. Thực tế số dư không "
        "bao giờ âm (từ đầu tháng và sau mỗi giao dịch đều từ 0đ trở lên), cuối tháng sau "
        "giao dịch 7 còn đúng 830.000đ. Cứ mỗi lần xong một giao dịch mà số dư ngay sau đó "
        "nhỏ hơn hẳn 1.500.000đ thì ngân hàng gửi một tin cảnh báo (số dư đầu tháng không "
        "tính là giao dịch). Cả tháng có đúng 3 tin cảnh báo, và không có hai giao dịch liên "
        "tiếp nào cùng bị cảnh báo. Chị Hà nhẩm thấy: nếu giữ nguyên số tiền và chiều thu/chi "
        "của từng khoản nhưng đổi chỗ thứ tự giao dịch 3 và giao dịch 6 cho nhau, hoặc chỉ "
        "đổi chỗ thứ tự giao dịch 4 và giao dịch 5 cho nhau, thì trong cả hai trường hợp giả "
        "định ấy tài khoản đều sẽ có lúc bị âm.\n"
        "Câu hỏi (tiền tính bằng nghìn đồng):\n"
        "1. L là bao nhiêu?\n"
        "2. X là chữ số nào?\n"
        "3. Giao dịch 4 là tiền vào (ghi 1) hay tiền ra (ghi 0)?\n"
        "4. m bằng bao nhiêu?\n"
        "5. Số dư cao nhất trong tháng, tính cả số dư đầu tháng, là bao nhiêu?\n"
        "6. Nếu bỏ dữ kiện về việc đổi chỗ hai giao dịch 4 và 5 (giữ nguyên mọi điều khác, kể "
        "cả dữ kiện đổi chỗ giao dịch 3 và 6), có bao nhiêu bộ (S, L, M, X, chiều giao dịch "
        "4, m) thỏa mãn?"
    ),
    "06": (
        "Trước Tết, bà nội mang theo ví có đúng 2.500.000đ đi đổi tiền mới để mừng tuổi. Tiền "
        "mới bà nhận chỉ gồm bốn mệnh giá 20.000đ, 50.000đ, 100.000đ, 200.000đ, mệnh giá nào "
        "cũng có ít nhất một tờ. Người đổi tiền thu phí bằng 8% tổng mệnh giá các tờ loại nhỏ "
        "(20.000đ và 50.000đ) cộng với 4% tổng mệnh giá các tờ loại lớn (100.000đ và "
        "200.000đ); bà trả cả tiền mới nhận về lẫn tiền phí từ ví. Sau đó bà mua thêm một số "
        "hộp mứt dừa (số nguyên từ 1 đến 5 hộp), mỗi hộp 85.000đ, cũng trả từ ví. Ngoài ra bà "
        "không thu hay chi gì khác; tối về kiểm lại trong ví còn đúng 357.000đ.\n"
        "Bà dùng hết toàn bộ số tờ tiền mới chia vào đúng 16 phong bì gồm hai loại là phong "
        "bì đỏ và phong bì vàng (loại nào cũng có ít nhất một cái). Mỗi phong bì đỏ bỏ đúng 2 "
        "tờ khác mệnh giá, và mọi phong bì đỏ đều có tổng số tiền bên trong bằng nhau. Mỗi "
        "phong bì vàng bỏ đúng 1 tờ. Tổng số tiền trong tất cả phong bì đỏ bằng tổng số tiền "
        "trong tất cả phong bì vàng, đồng thời số tiền trong mỗi phong bì đỏ lớn hơn hẳn số "
        "tiền trong bất kỳ phong bì vàng nào.\n"
        "Câu hỏi (tiền tính bằng nghìn đồng):\n"
        "1. Bà đã mua bao nhiêu hộp mứt dừa?\n"
        "2. Có bao nhiêu phong bì đỏ?\n"
        "3. Trong số tiền mới có bao nhiêu tờ 100.000đ?\n"
        "4. Bà trả phí đổi tiền bao nhiêu?\n"
        "5. Tổng tiền trong 5 phong bì có giá trị cao nhất là bao nhiêu?\n"
        "6. Có bao nhiêu bộ số lượng (số hộp mứt, số tờ 20.000đ, số tờ 50.000đ, số tờ "
        "100.000đ, số tờ 200.000đ, số phong bì đỏ) thỏa mãn mọi điều trên?"
    ),
    "07": (
        "Ngày giỗ, sáu người An, Bình, Cúc, Dũng, Hạnh, Phúc lần lượt vào thắp hương, mỗi "
        "người đúng một lượt khác nhau từ 1 đến 6. Biết chắc: An vào trước Bình (không nhất "
        "thiết liền nhau), nhưng An không vào ở lượt 1; Hạnh vào trước Phúc (không nhất thiết "
        "liền nhau).\n"
        "Sau đó cả sáu người, mỗi người nói đúng một câu:\n"
        "- An: \"Giữa An và Bình có đúng hai người khác.\"\n"
        "- Bình: \"Cúc vào trước An.\"\n"
        "- Cúc: \"Dũng vào ở lượt kế tiếp ngay sau Cúc.\"\n"
        "- Dũng: \"Phúc vào ở lượt lẻ (1, 3 hoặc 5).\"\n"
        "- Hạnh: \"Bình vào trước Hạnh.\"\n"
        "- Phúc: \"Người vào ở lượt kế tiếp ngay sau Hạnh là An hoặc Cúc.\"\n"
        "Biết rằng không có hai người nào vào ở hai lượt kế tiếp nhau mà cùng nói sai, và "
        "tính trong ba người vào ở các lượt lẻ (1, 3, 5) thì số người nói đúng nhiều hơn hẳn "
        "so với trong ba người vào ở các lượt chẵn (2, 4, 6).\n"
        "Mã người: An=1, Bình=2, Cúc=3, Dũng=4, Hạnh=5, Phúc=6.\n"
        "1. Phúc vào ở lượt thứ mấy?\n"
        "2. Tổng mã của tất cả những người nói sai là bao nhiêu?\n"
        "3. Nếu bỏ điều kiện so sánh số người nói đúng giữa nhóm lượt lẻ và nhóm lượt chẵn "
        "(giữ nguyên mọi dữ kiện và điều kiện khác), có bao nhiêu thứ tự thỏa mãn?\n"
        "4. Quay lại đề gốc, nếu Bình nói \"Cúc vào sau An\" thay cho câu cũ (giữ nguyên mọi "
        "dữ kiện và điều kiện khác của đề gốc), có bao nhiêu thứ tự thỏa mãn?\n"
        "5. Trong trường hợp ở câu 4, mã của người vào đầu tiên (lượt 1) là bao nhiêu?\n"
        "6. Trong trường hợp ở câu 3, mã của người vào cuối cùng (lượt 6) là bao nhiêu?"
    ),
    "08": (
        "Chiều 30 Tết, bình hoa trên bàn thờ đặt ở nhà trên bị vỡ. Lúc xảy ra chuyện, mỗi đứa "
        "trong năm đứa cháu Tí, Tèo, Bin (con trai) và Na, Mít (con gái) chỉ đang ở đúng một "
        "trong hai chỗ: nhà trên hoặc dưới bếp. Đúng một đứa trong năm đứa làm vỡ bình hoa; "
        "đứa làm vỡ lúc ấy tất nhiên đang ở nhà trên và chắc chắn nói dối. Mỗi đứa khai đúng "
        "một câu dưới đây (câu của đứa nói thật là đúng, câu của đứa nói dối là sai; câu ghép "
        "bằng \"và\" chỉ đúng khi cả hai vế cùng đúng, câu ghép bằng \"hoặc\" đúng khi có ít "
        "nhất một vế đúng):\n"
        "- Tí: \"Lúc ấy cháu ở dưới bếp, hoặc Tèo nói dối.\"\n"
        "- Tèo: \"Lúc ấy Bin ở cùng chỗ với cháu, và Mít không làm vỡ bình hoa.\"\n"
        "- Bin: \"Lúc ấy Tèo ở dưới bếp, và Na nói thật.\"\n"
        "- Na: \"Cháu không làm vỡ bình hoa, và lúc ấy Tí ở cùng chỗ với đứa làm vỡ.\"\n"
        "- Mít: \"Số đứa ở nhà trên lúc ấy bằng đúng số đứa nói dối trong năm đứa.\"\n"
        "Bà nội nhớ chắc chắn ba điều: ở nhà trên có ít nhất một đứa nói thật và ở dưới bếp "
        "cũng có ít nhất một đứa nói thật; lúc ấy ở nhà trên số cháu trai bằng số cháu gái; "
        "và trong cả năm đứa thì số đứa nói thật nhiều hơn hẳn số đứa nói dối.\n"
        "Mã: Tí=1, Tèo=2, Bin=3, Na=4, Mít=5.\n"
        "1. Mã của đứa làm vỡ bình hoa?\n"
        "2. Lúc ấy có bao nhiêu đứa đang ở nhà trên?\n"
        "3. Bin nói thật (ghi 1) hay nói dối (ghi 0)?\n"
        "4. Tổng mã của những đứa lúc ấy đang ở dưới bếp?\n"
        "5. Tổng mã của những đứa nói dối?\n"
        "6. Có bao nhiêu cách xác định đồng thời (đứa làm vỡ, chỗ đứng của từng đứa, ai nói "
        "thật ai nói dối) thỏa mãn mọi điều trên?"
    ),
}


def _unique(vals):
    s = set(vals)
    return s.pop() if len(s) == 1 else -1


# ---------- 05 ----------
def _w05(swap36=True, swap45=True, alert_rule=True, discount=True):
    out = []
    vals = range(1000, 4001, 500)
    for S, L, M in product(vals, repeat=3):
        if len({S, L, M}) < 3 or not (S > L):
            continue
        for x in range(10):
            for inflow in (1, 0):
                for m in range(4, 9):
                    c5 = 650 * m - (250 if (discount and m >= 7) else 0)
                    t4 = 600 if inflow else -600
                    txs = [S, -(2040 + 100 * x), L, t4, -c5, M, -880]
                    b = [1250]
                    for t in txs:
                        b.append(b[-1] + t)
                    if min(b) < 0 or b[-1] != 830:
                        continue
                    al = [i for i in range(1, 8) if b[i] < 1500]
                    if alert_rule:
                        if len(al) != 3 or any(al[j + 1] - al[j] == 1 for j in range(2)):
                            continue
                    if swap36:
                        b36 = [1250]
                        for t in (S, -(2040 + 100 * x), M, t4, -c5, L, -880):
                            b36.append(b36[-1] + t)
                        if min(b36) >= 0:
                            continue
                    if swap45:
                        b45 = [1250]
                        for t in (S, -(2040 + 100 * x), L, -c5, t4, M, -880):
                            b45.append(b45[-1] + t)
                        if min(b45) >= 0:
                            continue
                    out.append((S, L, M, x, inflow, m, max(b)))
    return out
# Unique world: (S=3000, L=2500, M=1500, X=8, inflow=1, m=7, peak=4510).
# Dropping swap45 leaves 4 worlds (adds 3 outflow m=4 worlds). Without >=7 discount: 0 worlds.


def _s05():
    w = _w05()
    no_45 = _w05(swap45=False)
    assert len(w) == 1 and len(no_45) == 4
    assert len(_w05(swap36=False)) > 1 and len(_w05(alert_rule=False)) > 1
    assert _w05(discount=False) == []
    S, L, M, x, inflow, m, peak = w[0]
    return [L, x, inflow, m, peak, len(no_45)]


# ---------- 06 ----------
def _w06(n_env=16, need_each=True, red_gt_yel=True):
    denoms = (20, 50, 100, 200)
    pairs = [(i, j, denoms[i] + denoms[j]) for i in range(4) for j in range(i + 1, 4)]
    sols = []
    for h in range(1, 6):
        for a in range(2 * n_env + 1):
            for b in range(2 * n_env + 1 - a):
                for c in range(2 * n_env + 1 - a - b):
                    for d in range(2 * n_env + 1 - a - b - c):
                        counts = (a, b, c, d)
                        if need_each and min(counts) < 1:
                            continue
                        tot_notes = a + b + c + d
                        if not (n_env + 1 <= tot_notes <= 2 * n_env - 1):
                            continue
                        r = tot_notes - n_env
                        N = 20 * a + 50 * b + 100 * c + 200 * d
                        # Exact check in 100đ (0.1 thousand): 8% of (20a+50b) + 4% of (100c+200d)
                        fee10 = 16 * a + 40 * b + 40 * c + 80 * d
                        if 25000 - 10 * N - fee10 - 850 * h != 3570:
                            continue
                        fee = fee10 // 10
                        for i, j, v_red in pairs:
                            if counts[i] < r or counts[j] < r or 2 * r * v_red != N:
                                continue
                            rem = list(counts)
                            rem[i] -= r
                            rem[j] -= r
                            max_yel = max(denoms[k] for k in range(4) if rem[k] > 0)
                            if red_gt_yel and not (v_red > max_yel):
                                continue
                            envs = sorted(
                                [v_red] * r + [denoms[k] for k in range(4) for _ in range(rem[k])],
                                reverse=True,
                            )
                            sols.append((h, r, c, fee, sum(envs[:5]), counts))
    return sols
# Near misses at h=3, N=1800, fee=88:
# - drop red_gt_yel -> unique (a=5,b=6,c=8,d=3, r=6, v_red=150 < max_yel=200).
# - drop need_each  -> 2 worlds with a=0: (0,8,8,3) and (0,8,14,0).
# - n_env=17        -> unique (a=5,b=6,c=4,d=5, r=3, v_red=300 > max_yel=200).


def _s06():
    assert _w06(red_gt_yel=False) == [(3, 6, 8, 88, 900, (5, 6, 8, 3))]
    assert len(_w06(need_each=False)) == 2
    assert _w06(n_env=17) == [(3, 3, 4, 88, 1300, (5, 6, 4, 5))]
    if not _w06():
        return []
    raise AssertionError("06 must be inconsistent")


# ---------- 07 ----------
P07 = "ABCDHP"  # An=1, Bình=2, Cúc=3, Dũng=4, Hạnh=5, Phúc=6


def _w07(b_flip=False, odd_gt_even=True, no_adj_false=True):
    out = []
    for p in permutations(P07):
        q = {k: i for i, k in enumerate(p)}
        if not (0 < q["A"] < q["B"] and q["H"] < q["P"]):
            continue
        truth = {
            "A": abs(q["A"] - q["B"]) == 3,
            "B": (q["C"] > q["A"]) if b_flip else (q["C"] < q["A"]),
            "C": q["D"] - q["C"] == 1,
            "D": q["P"] in (0, 2, 4),
            "H": q["B"] < q["H"],
            "P": (q["A"] == q["H"] + 1) or (q["C"] == q["H"] + 1),
        }
        seq = [truth[ch] for ch in p]
        if no_adj_false and any(not seq[i] and not seq[i + 1] for i in range(5)):
            continue
        if odd_gt_even and not (seq[0] + seq[2] + seq[4] > seq[1] + seq[3] + seq[5]):
            continue
        out.append((p, truth))
    return out


def _s07():
    code = {k: i + 1 for i, k in enumerate(P07)}
    base = _w07()
    no_oe = _w07(odd_gt_even=False)
    b_fl = _w07(b_flip=True)
    assert len(base) == 1 and len(no_oe) == 3 and len(b_fl) == 2
    assert len(_w07(no_adj_false=False)) == 31
    o, truth = base[0]
    false_sum = sum(code[k] for k in P07 if not truth[k])
    return [
        o.index("P") + 1,
        false_sum,
        len(no_oe),
        len(b_fl),
        _unique(code[p[0]] for p, _ in b_fl),
        _unique(code[p[-1]] for p, _ in no_oe),
    ]


# ---------- 08 ----------
def _w08(both_rooms_truth=True, eq_gender_up=True, maj_truth=True):
    out = []
    for c in range(1, 6):
        for T in product((False, True), repeat=5):
            if T[c - 1]:
                continue
            for up in product((False, True), repeat=5):
                if not up[c - 1]:
                    continue
                liars = 5 - sum(T)
                claims = [
                    (not up[0]) or (not T[1]),
                    (up[2] == up[1]) and (c != 5),
                    (not up[1]) and T[3],
                    (c != 4) and (up[0] == up[c - 1]),
                    sum(up) == liars,
                ]
                if list(T) != claims:
                    continue
                if both_rooms_truth:
                    if not (any(up[i] and T[i] for i in range(5))
                            and any((not up[i]) and T[i] for i in range(5))):
                        continue
                if eq_gender_up and sum(up[:3]) != sum(up[3:]):
                    continue
                if maj_truth and not (sum(T) > liars):
                    continue
                out.append((c, T, up))
    return out
# Near misses:
# - drop both_rooms_truth -> unique world (c=5 Mít, Tèo alone in kitchen lying).
# - drop maj_truth        -> 2 worlds (c=3 Bin or c=4 Na, 3 liars).
# - drop eq_gender_up     -> 6 worlds across all 5 possible culprits.


def _s08():
    assert len(_w08(both_rooms_truth=False)) == 1
    assert len(_w08(maj_truth=False)) == 2
    assert len(_w08(eq_gender_up=False)) == 6
    if not _w08():
        return []
    raise AssertionError("08 must be inconsistent")


def solve():
    return {"05": _s05(), "06": _s06(), "07": _s07(), "08": _s08()}


if __name__ == "__main__":
    for k, v in solve().items():
        print(k, v)
