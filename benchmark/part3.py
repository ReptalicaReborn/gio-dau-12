"""Giỗ Đầu 12, phần 3: items 09-12 (standalone, stdlib only, no network).

09, 10: recursive counterfactual reasoning, coupled hidden parameters, optimization.
11, 12: coupled regional semantics with counterfactual/quantitative constraints;
        partially underdetermined (expected answer -1 on undetermined slots).

items: dict "09".."12" -> Vietnamese prompt (scenario + 6 ordered integer questions).
solve(): dict same keys -> list of 6 ints, computed by exhaustive search with sanity checks.
The universal answer instruction is appended by the caller, not included here.
"""

from itertools import permutations, product

items = {
    "09": """Giỗ đầu ông Hòa. Bảy người họ hàng được mời: ông Tư, bà Tư (vợ ông Tư), chú Sáu (con trai ông bà Tư), cô Bảy (con gái ông bà Tư), anh Khang (con chú Sáu), chị Vy (vợ Khang) và em Minh (con cô Bảy). Hôm đó mỗi người hoặc rảnh hoặc bận; việc đi hay không theo đúng các quy tắc sau, không có ngoại lệ:
1. Ông Tư đi khi và chỉ khi ông rảnh.
2. Bà Tư đi khi và chỉ khi bà rảnh và ông Tư đi.
3. Chú Sáu đi khi và chỉ khi chú rảnh hoặc trường hợp ông Tư đi nhưng bà Tư không đi (ông đi một mình thì chú bỏ việc đi phụ ông).
4. Cô Bảy đi khi và chỉ khi cô rảnh, chú Sáu đi và bà Tư không đi (xe chú Sáu chỉ còn chỗ đón cô khi không chở bà Tư).
5. Anh Khang đi khi và chỉ khi anh rảnh và có ít nhất một trong hai người bà Tư, chú Sáu đi.
6. Chị Vy đi khi và chỉ khi chị rảnh và anh Khang không đi (hai vợ chồng trông tiệm, chỉ một người được vắng).
7. Em Minh đi khi và chỉ khi Minh rảnh và có đúng một trong hai người cô Bảy, chị Vy đi.
Quy ước giả định: "nếu X bị buộc vắng" (hoặc "bị buộc đi") nghĩa là X vắng (hoặc đi) bất kể quy tắc của X; tình trạng rảnh/bận của mọi người giữ nguyên như thực tế; những người còn lại vẫn theo quy tắc. Trong một tình huống, một người là "then chốt" nếu riêng người đó bị buộc vắng (thêm vào các giả định của tình huống ấy) thì tổng số người đi giảm ít nhất 2.
Dữ kiện: thực tế có đúng 3 người đi; biết thêm rằng nếu bà Tư bị buộc vắng thì có đúng 4 người đi.
Câu hỏi:
1. Có bao nhiêu bộ tình trạng rảnh/bận của 7 người phù hợp với mọi dữ kiện?
2. Có bao nhiêu người mà tình trạng rảnh/bận thực tế được xác định chắc chắn?
3. Nếu ông Tư bị buộc vắng và bà Tư bị buộc đi, có bao nhiêu người đi?
4. Nếu chú Sáu bị buộc vắng và cô Bảy bị buộc đi, có bao nhiêu người đi?
5. Trong tình huống "bà Tư bị buộc vắng", có bao nhiêu người then chốt?
6. Xét mọi cách chọn hai người khác nhau X, Y rồi cho X bị buộc vắng và Y bị buộc đi; số người đi lớn nhất trong các tình huống như vậy là bao nhiêu?""",

    "10": """Ba anh em góp tiền làm giỗ đầu cho cha: anh Hai, chị Ba, út Tư. Mọi số tiền tính bằng trăm nghìn đồng, là số nguyên không âm. Cách góp:
- Anh Hai góp h.
- Chị Ba góp b = (số nhỏ hơn giữa h và q) + p, với p, q là hai số nguyên không âm cố định chị đã tự đặt từ trước (không ai biết).
- Út Tư góp t = số nhỏ hơn giữa r và phần nguyên của (h + b) / 3, với r là số nguyên không âm cố định út đã tự đặt từ trước (không ai biết).
- Mẹ bù m = 40 - h - b - t nếu số này dương, ngược lại m = 0.
Khi giả định ai đó góp khác đi (hoặc bị buộc góp một mức cố định), p, q và r giữ nguyên, những người còn lại vẫn tính theo đúng cách trên.
Dữ kiện (đều đúng):
(a) Thực tế mẹ bù 14.
(b) Nếu anh Hai góp nhiều hơn thực tế 4 thì mẹ bù 9.
(c) Nếu anh Hai góp ít hơn thực tế 3 thì mẹ bù 19.
(d) Nếu anh Hai góp ít hơn thực tế 1, và trong giả định đó chị Ba bị buộc góp đúng 19, thì mẹ bù 5.
Câu hỏi:
1. Thực tế anh Hai góp bao nhiêu?
2. q bằng bao nhiêu?
3. Thực tế út Tư góp bao nhiêu?
4. Nếu anh Hai góp ít hơn thực tế 4 thì mẹ bù bao nhiêu?
5. Nếu chị Ba bị buộc góp 0 (anh Hai vẫn góp như thực tế) thì út Tư góp bao nhiêu?
6. Anh Hai cần góp ít nhất bao nhiêu (chị Ba, út Tư và mẹ vẫn tính theo quy tắc) để mẹ không phải bù (tức m = 0)?""",

    "11": """Bé Na (con gái anh Phúc và chị Hằng) học cách xưng hô cho buổi giỗ. Nhà quy ước như sau (chỉ dùng đúng quy ước này):
- Bên nội theo lệ miền Tây: các con của ông bà nội được gọi theo "thứ" từ lớn đến nhỏ: con đầu là Hai, con thứ hai là Ba, rồi Tư, Năm, Sáu (không có "Một"). Na gọi anh trai của bố là bác, em trai của bố là chú, chị hoặc em gái của bố đều là cô.
- Bên ngoại theo lệ Hà Nội: anh hoặc chị của mẹ đều là bác; em trai của mẹ là cậu; em gái của mẹ là dì.
Mã từ xưng hô: bác = 1, chú = 2, cô = 3, cậu = 4, dì = 5. Mã thứ: Hai = 2, Ba = 3, Tư = 4, Năm = 5, Sáu = 6.
Ông bà nội có đúng 5 người con, không ai sinh đôi: Phúc (nam), Lộc (nam), Thọ (nam), Mai (nữ), Đào (nữ). Ông bà ngoại có đúng 5 người con, không ai sinh đôi: Hằng (nữ), Sơn (nam), Tùng (nam), Thủy (nữ), Hà (nữ).
Dữ kiện:
- Hàng xóm gọi Mai là "cô Ba" (theo đúng thứ bên nội).
- Lộc lớn tuổi hơn Thọ; Đào và Thọ sinh liền nhau (không ai sinh giữa hai người).
- Thủy lớn tuổi hơn Hà; Tùng lớn tuổi hơn Sơn; Sơn và Hằng sinh liền nhau (không ai sinh giữa hai người).
- Trong 8 người cô, chú, bác, cậu, dì (tức 4 anh chị em ruột của Phúc và 4 anh chị em ruột của Hằng), Na gọi đúng 2 người là bác.
- Vẫn xét 8 người đó: nếu giả sử cả hai bên đều gọi mọi anh trai hoặc chị gái của bố/mẹ là bác, thì số người được Na gọi là bác sẽ nhiều hơn đúng 1 người so với khi giả sử cả hai bên chỉ gọi anh trai của bố/mẹ là bác (chị gái không gọi là bác).
Câu hỏi:
1. Mã thứ của Phúc.
2. Mã từ Na dùng để gọi Thọ.
3. Có bao nhiêu cặp thứ tự sinh (một thứ tự của 5 người con bên nội, một thứ tự của 5 người con bên ngoại) phù hợp với mọi dữ kiện?
4. Bên ngoại, Na gọi bao nhiêu người là dì?
5. Mã từ Na dùng để gọi Sơn.
6. Trong 8 người anh chị em ruột của bố và mẹ, tổng số người mà Na gọi là chú hoặc dì là bao nhiêu?""",

    "12": """Nhóm Zalo chuẩn bị giỗ có bốn người: Út Hiền và chị Tám là người miền Nam; cô Thoa và anh Quân là người miền Bắc. Mỗi người luôn dùng từ theo vùng của mình, nghĩa như sau:
- Người miền Nam: "thơm" là quả dứa; "mận" là quả roi; "chén" là bát ăn cơm; "đậu" (đứng một mình) là đậu xanh; "nem" (đứng một mình) là nem chua.
- Người miền Bắc: "mận" là quả mận (khác quả roi); "chén" là chén uống trà (khác bát ăn cơm); "đậu" (đứng một mình) là đậu phụ; "nem" (đứng một mình) là nem rán (khác nem chua).
Giá mua mỗi món (tính bằng nghìn đồng): quả dứa 20/trái; bát ăn cơm 15/cái; chén uống trà 10/cái; quả roi 30/ký; quả mận 45/ký; đậu xanh 25/gói; đậu phụ 15/gói; nem chua 40/hộp; nem rán 55/hộp.
Khi xuất tin nhắn, tên người gửi từ tin thứ hai trở đi bị mất. Sáu tin theo đúng thứ tự thời gian, mỗi tin là một yêu cầu mua riêng (không trùng nhau):
T1 (Út Hiền): "Mua 3 trái thơm, 10 cái chén."
T2 (không rõ): "Lấy 6 cái chén, 1 ký mận."
T3 (không rõ): "Mua 3 ký mận, 7 gói đậu."
T4 (không rõ): "Thêm 2 hộp nem, 2 cái chén."
T5 (không rõ): "Lấy 2 ký mận, 4 gói đậu."
T6 (không rõ): "Thêm 3 hộp nem, 1 gói đậu."
Dữ kiện:
- Cả bốn người đều gửi ít nhất một tin, và không có hai tin liên tiếp nào do cùng một người gửi.
- Nếu hiểu mọi từ "chén", "mận", "đậu", "nem" trong cả sáu tin đều theo nghĩa miền Bắc ("thơm" vẫn là quả dứa) thì tổng số tiền tính ra ít hơn tổng số tiền đúng (khi hiểu mỗi tin theo vùng của người gửi tin đó) là 75 nghìn đồng.
- Tổng số tiền đúng của các tin do anh Quân gửi là 310 nghìn đồng.
Câu hỏi (đơn vị: cái, ký, hộp, nghìn đồng):
1. Tổng số bát ăn cơm cần mua.
2. Tổng số ký quả roi cần mua.
3. Tổng số hộp nem rán cần mua.
4. Nếu riêng các tin của cô Thoa bị hiểu nhầm theo nghĩa miền Nam (các tin của ba người còn lại vẫn hiểu đúng theo vùng của họ), tổng số tiền của cả sáu tin là bao nhiêu nghìn đồng?
5. Có bao nhiêu cách gán người gửi cho T2, T3, T4, T5, T6 phù hợp với mọi dữ kiện?
6. Tổng số chén uống trà cần mua.""",
}


def _unique(values):
    """Single int value if all worlds agree, else -1. Caller guarantees non-empty."""
    s = {int(v) for v in values}
    return s.pop() if len(s) == 1 else -1


# ---------------------------------------------------------------- 09
_P09 = ["ongTu", "baTu", "Sau", "Bay", "Khang", "Vy", "Minh"]


def _att09(free, do=None):
    do = do or {}
    a = {}

    def set_(k, v):
        a[k] = bool(do[k]) if k in do else bool(v)

    set_("ongTu", free["ongTu"])
    set_("baTu", free["baTu"] and a["ongTu"])
    set_("Sau", free["Sau"] or (a["ongTu"] and not a["baTu"]))
    set_("Bay", free["Bay"] and a["Sau"] and not a["baTu"])
    set_("Khang", free["Khang"] and (a["baTu"] or a["Sau"]))
    set_("Vy", free["Vy"] and not a["Khang"])
    set_("Minh", free["Minh"] and (a["Bay"] != a["Vy"]))
    return a


def _n09(free, do=None):
    return sum(1 for v in _att09(free, do).values() if v)


def _pivots09(free, do):
    base = _n09(free, do)
    return sum(1 for x in _P09 if base - _n09(free, {**do, x: False}) >= 2)


def _solve09():
    all_worlds = [dict(zip(_P09, bits)) for bits in product([False, True], repeat=len(_P09))]
    clues = [
        lambda w: _n09(w) == 3,
        lambda w: _n09(w, {"baTu": False}) == 4,
    ]
    worlds = [w for w in all_worlds if all(c(w) for c in clues)]
    assert len(worlds) > 1
    for i in range(len(clues)):
        reduced = [w for w in all_worlds if all(c(w) for j, c in enumerate(clues) if j != i)]
        assert len(reduced) > len(worlds), f"09 clue {i} redundant"
    assert len({w["Sau"] for w in worlds}) == 2, "09 coupled branches expected"

    q1 = len(worlds)
    q2 = sum(1 for p in _P09 if len({w[p] for w in worlds}) == 1)
    q3 = _unique(_n09(w, {"ongTu": False, "baTu": True}) for w in worlds)
    q4 = _unique(_n09(w, {"Sau": False, "Bay": True}) for w in worlds)
    q5 = _unique(_pivots09(w, {"baTu": False}) for w in worlds)
    q6 = _unique(
        max(_n09(w, {x: False, y: True}) for x in _P09 for y in _P09 if x != y)
        for w in worlds
    )
    ans = [q1, q2, q3, q4, q5, q6]
    assert all(isinstance(x, int) and x >= 0 for x in ans)
    return ans


# ---------------------------------------------------------------- 10
def _run10(h, p, q, r, b=None):
    if b is None:
        b = min(h, q) + p
    t = min(r, (h + b) // 3)
    m = max(0, 40 - h - b - t)
    return h, b, t, m


_F10 = {
    "a": lambda h, p, q, r: _run10(h, p, q, r)[3] == 14,
    "b": lambda h, p, q, r: _run10(h + 4, p, q, r)[3] == 9,
    "c": lambda h, p, q, r: h >= 3 and _run10(h - 3, p, q, r)[3] == 19,
    "d": lambda h, p, q, r: h >= 1 and _run10(h - 1, p, q, r, b=19)[3] == 5,
}
# Clues analytically bound h, r <= 17 (from d), p <= 17 (from a), q <= 18 (from b).
_R10 = range(26)


def _solve10():
    # Pre-filter (h, r) via clue (d) only to keep irredundancy checks over full _R10^4 fast.
    hr_d = [(h, r) for h in _R10 for r in _R10 if _F10["d"](h, 0, 0, r)]
    worlds = [
        (h, p, q, r)
        for h, r in hr_d
        for p in _R10
        for q in _R10
        if _F10["a"](h, p, q, r) and _F10["b"](h, p, q, r) and _F10["c"](h, p, q, r)
    ]
    assert len(worlds) == 1
    h0, p0, q0, r0 = worlds[0]
    assert max(h0, p0, q0, r0) < 19, "10 analytical bound margin check"
    assert q0 < h0 and _run10(h0, p0, q0, r0)[2] < r0, "10 regime check"

    # Verify strict irredundancy of all four clues on a box covering all solutions.
    box = range(22)
    for drop_k in ("a", "b", "c"):
        sub = [
            (h, p, q, r)
            for h, r in hr_d if h in box and r in box
            for p in box
            for q in box
            if all(_F10[k](h, p, q, r) for k in ("a", "b", "c") if k != drop_k)
        ]
        assert len(sub) > 1, f"10 clue {drop_k} redundant"
    sub_no_d = [
        (h, p, q, r)
        for h in box
        for p in box
        for q in box
        for r in box
        if _F10["a"](h, p, q, r) and _F10["b"](h, p, q, r) and _F10["c"](h, p, q, r)
    ]
    assert len(sub_no_d) > 1, "10 clue d redundant"

    ans = [
        _unique(h for h, p, q, r in worlds),
        _unique(q for h, p, q, r in worlds),
        _unique(_run10(h, p, q, r)[2] for h, p, q, r in worlds),
        _unique(_run10(h - 4, p, q, r)[3] for h, p, q, r in worlds),
        _unique(_run10(h, p, q, r, b=0)[2] for h, p, q, r in worlds),
        _unique(
            min(h2 for h2 in range(60) if _run10(h2, p, q, r)[3] == 0)
            for h, p, q, r in worlds
        ),
    ]
    assert all(isinstance(x, int) and x >= 0 for x in ans)
    return ans


# ---------------------------------------------------------------- 11
_NOI11 = {"Phuc": "M", "Loc": "M", "Tho": "M", "Mai": "F", "Dao": "F"}
_NGOAI11 = {"Hang": "F", "Son": "M", "Tung": "M", "Thuy": "F", "Ha": "F"}


def _term_noi11(order, x):
    if _NOI11[x] == "F":
        return 3
    return 1 if order.index(x) < order.index("Phuc") else 2


def _term_ngoai11(order, x):
    if order.index(x) < order.index("Hang"):
        return 1
    return 4 if _NGOAI11[x] == "M" else 5


def _solve11():
    noi_orders = list(permutations(_NOI11))
    ngoai_orders = list(permutations(_NGOAI11))

    clues = [
        lambda o1, o2: o1[1] == "Mai",
        lambda o1, o2: o1.index("Loc") < o1.index("Tho"),
        lambda o1, o2: abs(o1.index("Dao") - o1.index("Tho")) == 1,
        lambda o1, o2: o2.index("Thuy") < o2.index("Ha"),
        lambda o1, o2: o2.index("Tung") < o2.index("Son"),
        lambda o1, o2: abs(o2.index("Son") - o2.index("Hang")) == 1,
        lambda o1, o2: (
            sum(_term_noi11(o1, x) == 1 for x in _NOI11 if x != "Phuc")
            + sum(_term_ngoai11(o2, x) == 1 for x in _NGOAI11 if x != "Hang")
            == 2
        ),
        lambda o1, o2: (
            (
                sum(o1.index(x) < o1.index("Phuc") for x in _NOI11)
                + sum(o2.index(x) < o2.index("Hang") for x in _NGOAI11)
            )
            - (
                sum(_NOI11[x] == "M" and o1.index(x) < o1.index("Phuc") for x in _NOI11)
                + sum(_NGOAI11[x] == "M" and o2.index(x) < o2.index("Hang") for x in _NGOAI11)
            )
            == 1
        ),
    ]

    noi_cand = [o1 for o1 in noi_orders if clues[0](o1, None) and clues[1](o1, None) and clues[2](o1, None)]
    ngoai_cand = [o2 for o2 in ngoai_orders if clues[3](None, o2) and clues[4](None, o2) and clues[5](None, o2)]
    worlds = [(o1, o2) for o1 in noi_cand for o2 in ngoai_cand if clues[6](o1, o2) and clues[7](o1, o2)]

    assert len(worlds) > 1
    proj1 = {o1 for o1, _ in worlds}
    proj2 = {o2 for _, o2 in worlds}
    assert len(proj1) >= 2 and len(proj2) >= 2 and len(worlds) < len(proj1) * len(proj2), (
        "11 non-Cartesian entanglement check"
    )
    all_pairs = [(o1, o2) for o1 in noi_orders for o2 in ngoai_orders]
    for idx in range(len(clues)):
        sub = [p for p in all_pairs if all(c(*p) for j, c in enumerate(clues) if j != idx)]
        assert len(sub) > len(worlds), f"11 clue {idx} redundant"

    ans = [
        _unique(o1.index("Phuc") + 2 for o1, _ in worlds),
        _unique(_term_noi11(o1, "Tho") for o1, _ in worlds),
        len(worlds),
        _unique(
            sum(_term_ngoai11(o2, x) == 5 for x in _NGOAI11 if x != "Hang")
            for _, o2 in worlds
        ),
        _unique(_term_ngoai11(o2, "Son") for _, o2 in worlds),
        _unique(
            sum(_term_noi11(o1, x) == 2 for x in _NOI11 if x != "Phuc")
            + sum(_term_ngoai11(o2, x) == 5 for x in _NGOAI11 if x != "Hang")
            for o1, o2 in worlds
        ),
    ]
    assert -1 in ans and any(x >= 0 for x in ans), "11 partially underdetermined check"
    return ans


# ---------------------------------------------------------------- 12
_SOUTH12 = {"Hien", "Tam"}
_PEOPLE12 = ["Hien", "Tam", "Thoa", "Quan"]
_PRICES12 = {
    "dua": 20,
    "bat": 15,
    "chentra": 10,
    "roi": 30,
    "manBac": 45,
    "dauxanh": 25,
    "dauphu": 15,
    "nemchua": 40,
    "nemran": 55,
}
_MSGS12 = [
    {"thom": 3, "chen": 10},  # T1
    {"chen": 6, "man": 1},    # T2
    {"man": 3, "dau": 7},     # T3
    {"nem": 2, "chen": 2},    # T4
    {"man": 2, "dau": 4},     # T5
    {"nem": 3, "dau": 1},     # T6
]


def _msg_goods12(msg, is_south):
    g = {k: 0 for k in _PRICES12}
    if "thom" in msg:
        g["dua"] += msg["thom"]
    if "chen" in msg:
        g["bat" if is_south else "chentra"] += msg["chen"]
    if "man" in msg:
        g["roi" if is_south else "manBac"] += msg["man"]
    if "dau" in msg:
        g["dauxanh" if is_south else "dauphu"] += msg["dau"]
    if "nem" in msg:
        g["nemchua" if is_south else "nemran"] += msg["nem"]
    return g


def _msg_cost12(msg, is_south):
    return sum(v * _PRICES12[k] for k, v in _msg_goods12(msg, is_south).items())


def _tally12(senders):
    totals = {k: 0 for k in _PRICES12}
    for msg, s in zip(_MSGS12, senders):
        for k, v in _msg_goods12(msg, s in _SOUTH12).items():
            totals[k] += v
    return totals


def _solve12():
    north_all_bill = sum(_msg_cost12(m, False) for m in _MSGS12)
    all_assigns = [["Hien", *rest] for rest in product(_PEOPLE12, repeat=5)]
    clues = [
        lambda s: len(set(s)) == 4,
        lambda s: all(s[i] != s[i + 1] for i in range(5)),
        lambda s: sum(_msg_cost12(_MSGS12[i], s[i] in _SOUTH12) for i in range(6)) - north_all_bill == 75,
        lambda s: sum(_msg_cost12(_MSGS12[i], s[i] in _SOUTH12) for i in range(6) if s[i] == "Quan") == 310,
    ]
    worlds = [s for s in all_assigns if all(c(s) for c in clues)]
    assert len(worlds) > 1
    region_patterns = {tuple(x in _SOUTH12 for x in s) for s in worlds}
    assert len(region_patterns) >= 2, "12 multi-region-pattern ambiguity check"
    for idx in range(len(clues)):
        sub = [s for s in all_assigns if all(c(s) for j, c in enumerate(clues) if j != idx)]
        assert len(sub) > len(worlds), f"12 clue {idx} redundant"

    tallies = [_tally12(w) for w in worlds]
    cf_thoa_south = [
        sum(_msg_cost12(_MSGS12[i], (w[i] in _SOUTH12) or (w[i] == "Thoa")) for i in range(6))
        for w in worlds
    ]
    ans = [
        _unique(g["bat"] for g in tallies),
        _unique(g["roi"] for g in tallies),
        _unique(g["nemran"] for g in tallies),
        _unique(cf_thoa_south),
        len(worlds),
        _unique(g["chentra"] for g in tallies),
    ]
    assert -1 in ans and any(x >= 0 for x in ans), "12 partially underdetermined check"
    return ans


def solve():
    return {"09": _solve09(), "10": _solve10(), "11": _solve11(), "12": _solve12()}


if __name__ == "__main__":
    import json
    print(json.dumps(solve()))
