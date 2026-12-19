"""Giỗ Đầu 12, part 1: items 01-04 (standard Vietnamese).

01, 02: multigenerational kinship terms with perspective shifts.
03, 04: fictional lunar calendar with overlapping constraints.
All four items are consistent (six integers each).
Stdlib only, no network. Run `python3 part1.py` to print solve().
"""

import datetime as dt
from itertools import permutations, product

_XUNG_HO = (
    "Quy ước xưng hô (kiểu miền Bắc, áp dụng đúng như sau, không dùng cách gọi khác):\n"
    "- Anh chị em ruột gọi nhau theo tuổi thật: người lớn hơn là anh (nam) hoặc chị (nữ), "
    "người nhỏ hơn là em.\n"
    "- Hai người cùng thế hệ nhưng khác nhánh: xét nơi hai nhánh tách ra, ai thuộc nhánh "
    "của người anh/chị thì là anh/chị, bất kể tuổi thật.\n"
    "- Anh chị em ruột và họ của bố: người thuộc vai trên bố là bác; vai dưới bố thì nam là "
    "chú, nữ là cô. Của mẹ: vai trên mẹ là bác; vai dưới mẹ thì nam là cậu, nữ là dì.\n"
    "- Vợ hoặc chồng của bác là bác; vợ của chú là thím; chồng của cô là chú; vợ của cậu là "
    "mợ; chồng của dì là chú.\n"
    "- Người con dâu, con rể gọi anh chị em của vợ/chồng mình như vợ/chồng mình gọi.\n"
)

items = {
    "01": (
        "Đại gia đình ông Bảo có đúng 15 người sau (mã số, tên, giới tính):\n"
        "1 ông Bảo (nam), 2 bà Hạnh (nữ), là vợ chồng.\n"
        "Bốn con ruột của ông bà: 3 Quang (nam), 4 Lan (nữ), 5 Minh (nam), 6 Thu (nữ). "
        "Không ai sinh cùng năm; thứ tự sinh chưa biết.\n"
        "Dâu, rể: 7 Ngọc (nữ) là vợ Quang, 8 Đức (nam) là chồng Lan, 9 Hà (nữ) là vợ Minh, "
        "10 Sơn (nam) là chồng Thu.\n"
        "Năm cháu: 11 Khang (nam, sinh 2010), 12 Vy (nữ, 2014), 13 Su (nữ, 2016), "
        "14 Bin (nam, 2008), 15 Na (nữ, 2012). Mỗi cháu là con của đúng một trong bốn cặp "
        "vợ chồng trên, và cặp nào cũng có ít nhất một con.\n\n"
        + _XUNG_HO +
        "- Cháu gọi bố mẹ của bố là ông nội, bà nội; bố mẹ của mẹ là ông ngoại, bà ngoại.\n\n"
        "Dữ kiện:\n"
        "a) Khang gọi Thu là cô và gọi Lan là bác.\n"
        "b) Vy và Khang là anh em ruột.\n"
        "c) Na gọi Hà là thím.\n"
        "d) Đức gọi Quang là em.\n"
        "e) Bin gọi tất cả anh chị em họ của mình là anh hoặc chị.\n\n"
        "Câu hỏi:\n"
        "1. Trong 15 người, Khang gọi bao nhiêu người là bác?\n"
        "2. Có bao nhiêu cháu gọi bà Hạnh là bà ngoại?\n"
        "3. Tổng mã số của những người mà Su gọi là mợ?\n"
        "4. Trong 15 người, Bin gọi bao nhiêu người là chú?\n"
        "5. Trong bốn cháu còn lại, Na gọi bao nhiêu người là em?\n"
        "6. Trong bốn cháu còn lại, bao nhiêu người gọi Khang là anh?"
    ),
    "02": (
        "Bốn đời nhà cụ Tạo có đúng 16 người sau (mã số, tên, giới tính):\n"
        "Đời 1: 1 cụ Tạo (nam) và 2 cụ Lụa (nữ), vợ chồng.\n"
        "Đời 2, ba con ruột của hai cụ: 3 Hùng (nam), 4 Mai (nữ), 5 Dũng (nam); thứ tự sinh "
        "chưa biết. Vợ chồng của họ: 6 Liên (nữ, vợ Hùng), 7 Phúc (nam, chồng Mai), "
        "8 Xuân (nữ, vợ Dũng).\n"
        "Đời 3: 9 Tâm (nữ, sinh 1985), 10 Long (nam, 1988), 11 Bình (nam, 1983), "
        "12 Yến (nữ, 1990). Mỗi người là con của đúng một trong ba cặp đời 2; một cặp có thể "
        "có nhiều con hoặc không có con nào. 13 Kiên (nam) là chồng Tâm, 14 Thảo (nữ) là vợ "
        "Long.\n"
        "Đời 4: 15 Bống (nữ, 2012) là con Tâm và Kiên; 16 Tít (nam, 2009) là con Long và "
        "Thảo.\n"
        "Không có quan hệ họ hàng nào khác giữa 16 người này.\n\n"
        + _XUNG_HO +
        "- Bố mẹ của bố là ông nội, bà nội; của mẹ là ông ngoại, bà ngoại. Bố mẹ của ông bà "
        "là cụ.\n"
        "- Người khác cách hai đời ở trên: nếu bố (hoặc mẹ) gọi người đó là X thì mình gọi là "
        "\"ông X\" (người nam) hoặc \"bà X\" (người nữ), ví dụ ông chú, bà cô, bà thím.\n\n"
        "Dữ kiện:\n"
        "a) Bống gọi Phúc là ông chú.\n"
        "b) Tít gọi Hùng là ông bác và gọi Xuân là bà mợ.\n"
        "c) Bình gọi Tâm là em.\n\n"
        "Câu hỏi:\n"
        "1. Bống gọi bao nhiêu người là ông chú?\n"
        "2. Tít gọi bao nhiêu người là bác (đúng một chữ \"bác\", không kèm ông/bà)?\n"
        "3. Tổng mã số của những người mà Bống gọi là cậu?\n"
        "4. Tít gọi bao nhiêu người bằng danh xưng bắt đầu bằng chữ \"ông\" hoặc \"bà\"?\n"
        "5. Trong đời 4, bao nhiêu người gọi Tít là anh?\n"
        "6. Tổng mã số của những người mà Bống gọi là bác (đúng một chữ \"bác\")?"
    ),
    "03": (
        "Nhà anh Tuấn dùng một cuốn lịch âm giả định (không dùng lịch âm thật). Dương lịch "
        "vẫn là lịch thường; ngày 24/10/2041 là Thứ Năm.\n"
        "Theo lịch giả định: mùng 1 tháng Mười âm là ngày 24/10/2041. Sau đó các tháng nối "
        "tiếp nhau như sau: tháng Mười có 30 ngày, tháng Mười Một có 29 ngày, tiếp theo là "
        "tháng Mười Một nhuận có 30 ngày, rồi tháng Chạp có 29 ngày. Hết tháng Chạp là mùng "
        "1 Tết.\n\n"
        "Năm nay có hai đám giỗ:\n"
        "- Ông nội mất ngày 30 tháng Mười Một (tháng thường).\n"
        "- Bà ngoại mất ngày 3 tháng Mười Một nhuận (của một năm nhuận trước đây).\n"
        "Quy tắc của dòng họ:\n"
        "(R1) Người mất trong tháng thường thì ngày giỗ chính tính theo tháng thường cùng tên. "
        "Người mất trong tháng nhuận thì: năm nào có tháng nhuận cùng tên, giỗ chính tính theo "
        "tháng nhuận đó; năm không có thì tính theo tháng thường.\n"
        "(R2) Nếu tháng tính giỗ không có ngày đó thì giỗ chính là ngày cuối của tháng ấy.\n"
        "(R3) Được làm giỗ đúng ngày giỗ chính, hoặc sớm hơn tối đa 7 ngày; không được làm muộn.\n"
        "(R4) Nếu làm sớm thì phải vào Thứ Bảy hoặc Chủ Nhật. Làm đúng ngày giỗ chính thì thứ "
        "nào cũng được.\n"
        "(R5) Không làm giỗ vào ngày mùng 1 hoặc ngày rằm (15) âm lịch.\n"
        "(R6) Tuấn phải có mặt ở giỗ ông nội; Tuấn ở nhà từ ngày 15/12/2041 đến hết "
        "3/1/2042. Giỗ bà ngoại không cần Tuấn.\n"
        "(R7) Hai giỗ không được làm cùng ngày, và hai ngày làm phải cách nhau ít nhất 3 ngày "
        "(ví dụ ngày 5 và ngày 8 là được).\n\n"
        "Câu hỏi (ngày viết dạng số YYYYMMDD, ví dụ 20420105):\n"
        "1. Ngày giỗ chính của ông nội (dương lịch)?\n"
        "2. Ngày giỗ chính của bà ngoại (dương lịch)?\n"
        "3. Xét riêng giỗ ông nội (R2 đến R6), có bao nhiêu ngày có thể làm?\n"
        "4. Xét riêng giỗ bà ngoại (R2 đến R5), có bao nhiêu ngày có thể làm?\n"
        "5. Có bao nhiêu cặp (ngày làm giỗ ông, ngày làm giỗ bà) thỏa mọi quy tắc?\n"
        "6. Từ ngày giỗ chính của bà ngoại đến mùng 1 Tết là bao nhiêu ngày (ví dụ từ ngày 5 "
        "đến ngày 8 là 3 ngày)?"
    ),
    "04": (
        "Họ Nguyễn ở quê dùng một cuốn lịch âm giả định (không dùng lịch âm thật). Dương lịch "
        "vẫn là lịch thường; ngày 27/6/2043 là Thứ Bảy.\n"
        "Theo lịch giả định: mùng 1 tháng Sáu âm là ngày 27/6/2043; tháng Sáu có 29 ngày, "
        "tháng Bảy có 30 ngày, tháng Tám có 29 ngày.\n\n"
        "Sắp tới có hai đám giỗ ở nhà thờ họ:\n"
        "- Chú Tư mất ngày 30 tháng Sáu.\n"
        "- Cụ bà mất ngày mùng 2 tháng Bảy.\n"
        "Quy tắc:\n"
        "(R1) Nếu tháng không có ngày mất thì giỗ chính là ngày cuối tháng đó.\n"
        "(R2) Mỗi giỗ được làm đúng ngày giỗ chính hoặc sớm hơn tối đa 7 ngày, không làm muộn.\n"
        "(R3) Làm sớm thì phải vào Thứ Bảy hoặc Chủ Nhật; đúng ngày giỗ chính thì thứ nào cũng "
        "được.\n"
        "(R4) Không làm giỗ vào mùng 1 hoặc rằm âm lịch.\n"
        "(R5) Chị Hằng (cháu gái của cụ bà) phải có mặt ở giỗ cụ bà. Chị làm theo ca: cứ "
        "làm ba ngày thì nghỉ một ngày, lặp lại đều đặn; ngày 3/7/2043 là một ngày nghỉ. "
        "Chị chỉ dự được vào ngày nghỉ.\n"
        "(R6) Có thể gộp hai giỗ vào một ngày nếu ngày đó hợp lệ cho cả hai giỗ. Nếu làm riêng "
        "thì hai ngày phải khác nhau và không liền kề.\n\n"
        "Câu hỏi (ngày viết dạng số YYYYMMDD, ví dụ 20430815):\n"
        "1. Ngày giỗ chính của chú Tư (dương lịch)?\n"
        "2. Ngày giỗ chính của cụ bà (dương lịch)?\n"
        "3. Có bao nhiêu ngày có thể làm giỗ gộp?\n"
        "4. Nếu làm riêng, có bao nhiêu cặp (ngày giỗ chú Tư, ngày giỗ cụ bà) hợp lệ?\n"
        "5. Ngày rằm tháng Bảy âm (dương lịch)?\n"
        "6. Trong tháng Bảy âm, có bao nhiêu ngày Thứ Bảy hoặc Chủ Nhật là ngày nghỉ của chị "
        "Hằng và không phải mùng 1 hay rằm?"
    ),
}


# ---------- kinship engine (01, 02) ----------
class _Fam:
    """people: id -> (gender 'M'/'F', generation). parents: child -> (father, mother).
    spouse: symmetric dict. key: birth key, smaller = older (only compared among siblings)."""

    def __init__(self, people, parents, spouse, key):
        self.g = {i: p[0] for i, p in people.items()}
        self.gen = {i: p[1] for i, p in people.items()}
        self.par = parents
        self.sp = spouse
        self.key = key

    def ancestors(self, x):
        res, todo = {x: 0}, [x]
        while todo:
            y = todo.pop()
            for p in self.par.get(y, ()):
                res[p] = res[y] + 1
                todo.append(p)
        return res

    def senior(self, a, b):
        """True if a ranks above b (same generation, blood related)."""
        A, B = self.ancestors(a), self.ancestors(b)
        common = [c for c in A if c in B and c not in (a, b)]
        assert common, (a, b)
        lca = min(common, key=lambda c: A[c])
        # children of the lca on each side
        ca = a if A[lca] == 1 else next(c for c in A if A[c] == A[lca] - 1 and lca in self.par.get(c, ()))
        cb = b if B[lca] == 1 else next(c for c in B if B[c] == B[lca] - 1 and lca in self.par.get(c, ()))
        return self.key[ca] < self.key[cb]

    def related(self, a, b):
        A, B = self.ancestors(a), self.ancestors(b)
        return any(c in B for c in A)

    def term(self, s, t):
        d = self.gen[s] - self.gen[t]
        par = self.par.get(s, ())
        if d == 0:
            if not self.related(s, t):
                return self.term(self.sp[s], t)  # in-law speaks as spouse
            return ("anh" if self.g[t] == "M" else "chị") if self.senior(t, s) else "em"
        if d == 1:
            if t in par:
                return "bố" if self.g[t] == "M" else "mẹ"
            for i, p in enumerate(par):
                for r, inlaw in ((t, False), (self.sp.get(t), True)):
                    if r is None or not self.related(p, r) or r == p:
                        continue
                    if self.senior(r, p):
                        return "bác"
                    if i == 0:
                        base = "chú" if self.g[r] == "M" else "cô"
                    else:
                        base = "cậu" if self.g[r] == "M" else "dì"
                    if inlaw:
                        base = {"chú": "thím", "cô": "chú", "cậu": "mợ", "dì": "chú"}[base]
                    return base
            raise ValueError((s, t))
        if d == 2:
            for i, p in enumerate(par):
                if t in self.par.get(p, ()):
                    return ("ông " if self.g[t] == "M" else "bà ") + ("nội" if i == 0 else "ngoại")
            for p in par:
                if self.related(p, t) or (t in self.sp and self.related(p, self.sp[t])):
                    return ("ông " if self.g[t] == "M" else "bà ") + self.term(p, t)
            raise ValueError((s, t))
        if d == 3 and t in self.ancestors(s):
            return "cụ"
        raise ValueError((s, t))


def _answers(worlds):
    """Common value per question across all consistent worlds, -1 if they differ."""
    if not worlds:
        return []
    return [w[0] if len(set(w)) == 1 else -1 for w in zip(*worlds)]


# ---------- 01 ----------
def _w01(drop=()):
    people = {1: ("M", 1), 2: ("F", 1), 3: ("M", 2), 4: ("F", 2), 5: ("M", 2), 6: ("F", 2),
              7: ("F", 2), 8: ("M", 2), 9: ("F", 2), 10: ("M", 2),
              11: ("M", 3), 12: ("F", 3), 13: ("F", 3), 14: ("M", 3), 15: ("F", 3)}
    spouse = {3: 7, 4: 8, 5: 9, 6: 10}
    spouse.update({v: k for k, v in list(spouse.items())})
    year = {11: 2010, 12: 2014, 13: 2016, 14: 2008, 15: 2012}
    couple = {3: (3, 7), 4: (8, 4), 5: (5, 9), 6: (10, 6)}  # (father, mother)
    out = []
    for order in permutations((3, 4, 5, 6)):
        for asg in product((3, 4, 5, 6), repeat=5):
            if set(asg) != {3, 4, 5, 6}:
                continue
            parents = {c: (1, 2) for c in (3, 4, 5, 6)}
            parents.update({k: couple[a] for k, a in zip(range(11, 16), asg)})
            key = {c: order.index(c) for c in (3, 4, 5, 6)}
            key.update(year)
            F = _Fam(people, parents, spouse, key)
            T = F.term
            kids = range(11, 16)
            clues = {
                "a": T(11, 6) == "cô" and T(11, 4) == "bác",
                "b": parents[11] == parents[12],
                "c": T(15, 9) == "thím",
                "d": T(8, 3) == "em",
                "e": all(T(14, k) in ("anh", "chị") for k in kids
                         if k != 14 and parents[k] != parents[14]),
            }
            if not all(v for k, v in clues.items() if k not in drop):
                continue
            others = lambda x: [k for k in kids if k != x]
            out.append((
                sum(T(11, t) == "bác" for t in range(1, 16) if t != 11),
                sum(T(k, 2) == "bà ngoại" for k in kids),
                sum(t for t in range(1, 16) if t != 13 and T(13, t) == "mợ"),
                sum(T(14, t) == "chú" for t in range(1, 16) if t != 14),
                sum(T(15, k) == "em" for k in others(15)),
                sum(T(k, 11) == "anh" for k in others(11)),
            ))
    return out
# Truth: order Lan > Quang > Minh > Thu. Khang, Vy of Minh; Na of Quang; Su of Lan;
# Bin of Thu. Traps: Bin (oldest, 2008) is "em" to every cousin; Su (youngest) is
# "chị" to every cousin; Khang (2010) is "em" of Na (2012).
# Near misses (each clue is necessary, checked in _s01):
# drop (d) -> Quang may be older than Lan: Su calls Quang, Ngọc "bác" (Q3 = 9) and
#   Na, now from the top branch, calls all four cousins "em" (Q5 = 4).
# drop (e) -> Bin may be Lan's son and Su Thu's daughter (Lan above Minh, Thu
#   below): Su has no "mợ" (Q3 = 0) and Bin calls Sơn "chú" (Q4 = 1).
# drop (a), (b) or (c) -> several parentages, answers split.


def _s01():
    w = _w01()
    assert len(w) == 1, w
    for c in "abcde":
        assert len(set(_w01(drop=c))) > 1, c  # every clue is needed
    return list(w[0])


# ---------- 02 ----------
def _w02(drop=()):
    people = {1: ("M", 1), 2: ("F", 1), 3: ("M", 2), 4: ("F", 2), 5: ("M", 2),
              6: ("F", 2), 7: ("M", 2), 8: ("F", 2),
              9: ("F", 3), 10: ("M", 3), 11: ("M", 3), 12: ("F", 3), 13: ("M", 3), 14: ("F", 3),
              15: ("F", 4), 16: ("M", 4)}
    spouse = {3: 6, 4: 7, 5: 8, 9: 13, 10: 14}
    spouse.update({v: k for k, v in list(spouse.items())})
    year = {9: 1985, 10: 1988, 11: 1983, 12: 1990}
    couple = {3: (3, 6), 4: (7, 4), 5: (5, 8)}
    out, worlds = [], []
    for order in permutations((3, 4, 5)):
        for asg in product((3, 4, 5), repeat=4):
            parents = {c: (1, 2) for c in (3, 4, 5)}
            parents.update({k: couple[a] for k, a in zip((9, 10, 11, 12), asg)})
            parents[15] = (13, 9)
            parents[16] = (10, 14)
            key = {c: order.index(c) for c in (3, 4, 5)}
            key.update(year)
            key.update({15: 2012, 16: 2009})
            F = _Fam(people, parents, spouse, key)
            T = F.term
            clues = {
                "a": T(15, 7) == "ông chú",
                "b": T(16, 3) == "ông bác" and T(16, 8) == "bà mợ",
                "c": T(11, 9) == "em",
            }
            if not all(v for k, v in clues.items() if k not in drop):
                continue
            worlds.append((order, asg))
            s15 = {t: T(15, t) for t in range(1, 17) if t != 15}
            s16 = {t: T(16, t) for t in range(1, 17) if t != 16}
            out.append((
                sum(v == "ông chú" for v in s15.values()),
                sum(v == "bác" for v in s16.values()),
                sum(t for t, v in s15.items() if v == "cậu"),
                sum(v.split()[0] in ("ông", "bà") for v in s16.values()),
                int(T(15, 16) == "anh"),
                sum(t for t, v in s15.items() if v == "bác"),
            ))
    return out, worlds
# Truth: Hùng > Mai > Dũng (b, plus a: Tâm's father is Hùng since Mai is below him).
# Long is Mai's son (b). Bình calls Tâm "em": as a cousin from a junior branch he
# would say "chị", so Bình is Tâm's full brother (Hùng's son). Yến may be the child
# of any of the three couples (d holds in all three), so Q2 (Tít's "bác": Tâm, Bình,
# Kiên, plus Yến only if she is Hùng's daughter) is -1. Every other answer is the
# same in all three worlds. Traps: Bình (1983) is "chú" to nobody, he is Bống's
# "bác" as her mother's elder brother; Tít (2009) is "em" of Bống (2012).
# Near misses: adding "each couple has a child" would force Yến to Dũng, Q2 = 3.
# Drop (c) -> Bình may be Mai's or Dũng's son, Bống's "bác" set and "cậu" set change.
# A clue "Yến gọi Bình là anh" would add nothing (true in all three worlds).


def _s02():
    out, worlds = _w02()
    assert len(worlds) == 3 and len({w[1][3] for w in worlds}) == 3, worlds
    assert sorted({o[1] for o in out}) == [3, 4]
    assert len(_w02(drop="c")[1]) > 3
    return _answers(out)


# ---------- lunar helpers (03, 04) ----------
def _lunar(anchor, months):
    """months: list of (name, length). Returns {(name, day): date} and the date after."""
    m, d = {}, anchor
    for name, n in months:
        for k in range(1, n + 1):
            m[(name, k)] = d + dt.timedelta(k - 1)
        d += dt.timedelta(n)
    return m, d


def _ymd(d):
    return d.year * 10000 + d.month * 100 + d.day


def _feasible(main, lunar_of, early=7, avail=lambda d: True):
    out = []
    for k in range(early, -1, -1):
        d = main - dt.timedelta(k)
        if lunar_of[d][1] in (1, 15):
            continue
        if d != main and d.weekday() < 5:
            continue
        if avail(d):
            out.append(d)
    return out


def _main_day(cal, lens, month, day):
    return cal[(month, min(day, lens[month]))]


# ---------- 03 ----------
def _w03(leap_rule=True, tuan_from=dt.date(2041, 12, 15), gap=3):
    months = [("10", 30), ("11", 29), ("11n", 30), ("12", 29)]
    lens = dict(months)
    cal, tet = _lunar(dt.date(2041, 10, 24), months)
    assert dt.date(2041, 10, 24).weekday() == 3  # Thursday, as stated
    rev = {v: k for k, v in cal.items()}
    ong = _main_day(cal, lens, "11", 30)  # normal month, 29 days -> 29/11
    ba = _main_day(cal, lens, "11n" if leap_rule else "11", 3)
    tuan = lambda d: tuan_from <= d <= dt.date(2042, 1, 3)
    A = _feasible(ong, rev, avail=tuan)
    B = _feasible(ba, rev)
    pairs = [(a, b) for a in A for b in B if abs((a - b).days) >= gap]
    return [_ymd(ong), _ymd(ba), len(A), len(B), len(pairs), (tet - ba).days]
# Truth: ông 29/11 = 21/12/2041 (Sat), bà 3/11 nhuận = 24/12/2041 (Tue).
# Ông: window 14-21/12, weekend days 14, 15, 21; Tuấn arrives 15 -> {15, 21}.
# Bà: window 17-24/12, 21 Sat ok, 22 Sun is mùng 1 nhuận (R5) -> {21, 24}.
# Pairs with gap >= 3: (15,21), (15,24), (21,24) -> 3. Tết = 19/2/2042, 57 days.
# Near misses: reading 30/11 in the 30-day leap month gives 20/1/2042; using the
# normal month for bà gives 25/11/2041; with Tuấn home from 16/12 only 21/12 is left
# for ông and the pair count drops to 1; with gap 4, (21,24) fails -> 2.


def _s03():
    w = _w03()
    assert _w03(tuan_from=dt.date(2041, 12, 16))[4] == 1
    assert _w03(gap=4)[4] == 2
    assert _w03(leap_rule=False)[1] == 20411125
    return w


# ---------- 04 ----------
def _w04(first_off=dt.date(2043, 7, 3), allow_merge=True):
    months = [("6", 29), ("7", 30), ("8", 29)]
    lens = dict(months)
    cal, _ = _lunar(dt.date(2043, 6, 27), months)
    assert dt.date(2043, 6, 27).weekday() == 5  # Saturday, as stated
    rev = {v: k for k, v in cal.items()}
    tu = _main_day(cal, lens, "6", 30)  # month 6 has 29 days
    cu = _main_day(cal, lens, "7", 2)
    off = lambda d: (d - first_off).days % 4 == 0
    A = _feasible(tu, rev)
    B = _feasible(cu, rev, avail=off)
    merged = [d for d in A if d in B] if allow_merge else []
    pairs = [(a, b) for a in A for b in B if abs((a - b).days) >= 2]
    ram7 = cal[("7", 15)]
    weekend_off = [d for (m, k), d in cal.items() if m == "7" and k not in (1, 15)
                   and d.weekday() >= 5 and off(d)]
    return [_ymd(tu), _ymd(cu), len(merged), len(pairs), _ymd(ram7), len(weekend_off)]
# Calendar: tháng 6 = 27/6-25/7, tháng 7 = 26/7-24/8, rằm 7 = 9/8 (Sun).
# Chú Tư: 30/6 does not exist -> 29/6 = 25/7 (Sat). Window 18-25/7, weekends 18, 19, 25.
# Cụ bà: 2/7 = 27/7 (Mon). Window 20-27/7: 25 Sat, 26 Sun is mùng 1 (out), 27 main.
# Hằng's days off: 3/7 + 4k -> ..., 19, 23, 27, 31/7, 4, 8, 12, ... /8. So cụ bà only {27}.
# Merge needs a day in both lists: 25 is not a day off -> 0 merged days.
# Separate pairs (different, not adjacent): (18,27), (19,27), (25,27) -> 3.
# Weekend days off in tháng 7: 8/8 Sat, 16/8 Sun (24/8 Mon, 31/7 Fri, ...) -> 2.
# Near misses: if Hằng's first day off were 1/7, her days off include 25/7, so a
# merged giỗ on 25/7 works (Q3 = 1); reading 30/6 as 26/7 lands on mùng 1 tháng 7.


def _s04():
    w = _w04()
    assert _w04(first_off=dt.date(2043, 7, 1))[2] == 1
    return w


def _base_solve():
    return {"01": _s01(), "02": _s02(), "03": _s03(), "04": _s04()}


# Hard edition. Each hypothetical starts from the original facts.
extra = {
'01':"""Hai gia phả khác nhau nếu khác thứ tự sinh của bốn người con hoặc khác cặp bố mẹ của ít nhất một cháu.
4. Bỏ riêng dữ kiện c), có bao nhiêu gia phả mà Na gọi đúng bốn cháu còn lại là em?
5. Vẫn bỏ riêng c), xét các gia phả vừa đếm ở câu 4. Tính tổng các giá trị khác nhau của tổng mã ở câu 3, mỗi giá trị chỉ tính một lần.
6. Khôi phục c), bỏ riêng b). Trong các gia phả mà có đúng ba cháu gọi bà Hạnh là bà ngoại, có bao nhiêu gia phả mà Khang được đúng hai cháu khác gọi là anh?""",
'02':"""Ở ba câu sau, xét thêm điều kiện mỗi cặp đời 2 phải có con. Đếm riêng từng thứ tự sinh của ba anh chị em đời 2 và từng cách gán bố mẹ cho bốn người mã 9 đến 12.
4. Bỏ riêng b), có bao nhiêu gia phả mà Tít gọi đúng bốn người là bác (đúng một chữ)?
5. Trong số vừa đếm, có bao nhiêu gia phả mà tổng mã những người Bống gọi là bác (đúng một chữ) lớn hơn 20?
6. Khôi phục b), bỏ riêng a). Trong các gia phả mà Bống gọi Tít là anh, tổng mã những người Bống gọi là bác (đúng một chữ) có bao nhiêu giá trị khác nhau?""",
'03':"""Ba câu sau xét mọi lịch thỏa cả R1 đến R7. Chi phí tính bằng điểm, bằng tổng số ngày cúng sớm của cả hai đám cộng 4 điểm nếu hai ngày cúng không cùng tuần (tuần từ thứ Hai đến Chủ nhật).
4. Có bao nhiêu cặp ngày cúng hợp lệ?
5. Nếu tăng khoảng cách tối thiểu lên 4 ngày, chi phí nhỏ nhất là bao nhiêu?
6. Trở về khoảng cách 3 ngày. Nếu Tuấn có thể về từ 14/12 thay vì 15/12 và cả hai đám đều phải cúng sớm, ngày cúng ông của lịch có chi phí nhỏ nhất là ngày nào?""",
'04':"""Với ba câu sau, bỏ dữ kiện ngày 3/7 là ngày nghỉ. Xét bốn lịch ca có ngày nghỉ đầu tiên trong tháng 7 dương lần lượt là ngày 1, 2, 3 hoặc 4. Mỗi lịch vẫn lặp chu kỳ bốn ngày cả trước lẫn sau ngày nghỉ ấy.
4. Có bao nhiêu lịch ca cho phép gộp giỗ?
5. Tính tổng số bộ (lịch ca, ngày cúng chú Tư, ngày cúng cụ bà) hợp lệ nếu làm riêng.
6. Chỉ xét các lịch ca cho phép làm riêng. Trong tháng Bảy âm, có bao nhiêu ngày cuối tuần khác mùng 1 và rằm mà Hằng được nghỉ theo ít nhất một trong các lịch ca này?"""}
for k,tail in extra.items():
    items[k]=items[k].rsplit('\n4. ',1)[0]+'\n'+tail


def solve():
    keys=_base_solve()
    eligible=[r for r in _w01('c') if r[4]==4]
    keys['01'][3:]=[len(eligible),sum({r[2] for r in eligible}),sum(r[1]==3 and r[5]==2 for r in _w01('b'))]
    def complete(drop):
        rows,worlds=_w02(drop)
        return [r for r,(_,asg) in zip(rows,worlds) if len(set(asg))==3]
    four=[r for r in complete('b') if r[1]==4]
    keys['02'][3:]=[len(four),sum(r[5]>20 for r in four),len({r[5] for r in complete('a') if r[4]})]
    cal,_=_lunar(dt.date(2041,10,24),[('10',30),('11',29),('11n',30),('12',29)])
    rev={v:k for k,v in cal.items()}
    o,b=cal['11',29],cal['11n',3]
    def schedules(start,gap,early=False):
        for x in _feasible(o,rev,avail=lambda d:d>=dt.date(2041,12,start)):
            for y in _feasible(b,rev):
                if abs((x-y).days)<gap or early and (x==o or y==b):continue
                yield (o-x).days+(b-y).days+4*(x.isocalendar()[:2]!=y.isocalendar()[:2]),x
    costs=list(schedules(14,3,True))
    keys['03'][3:]=[len(list(schedules(15,3))),min(schedules(15,4))[0],_answers([[_ymd(d)] for c,d in costs if c==min(costs)[0]])[0]]
    shifts={dt.date(2043,7,i):_w04(dt.date(2043,7,i)) for i in range(1,5)}
    cal,_=_lunar(dt.date(2043,6,27),[('6',29),('7',30),('8',29)])
    keys['04'][3:]=[sum(v[2]>0 for v in shifts.values()),sum(v[3] for v in shifts.values()),sum(m=='7' and n not in (1,15) and d.weekday()>=5 and any(v[3] and (d-s).days%4==0 for s,v in shifts.items()) for (m,n),d in cal.items())]
    return keys

if __name__ == "__main__":
    for k, v in solve().items():
        print(k, v)

