"""Kiểm tra nhanh cấu trúc và khả năng tiếp cận của tệp HTML (TH2, TH3).
Dùng: python tools/kiem_tra_html.py web/index.html web/mo-tai-khoan.html
Tác giả: Tánh Nguyễn. Không thay thế W3C Nu HTML Checker; dùng để tự kiểm tra trước khi nộp."""
import sys
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.doctype = False
        self.lang = None
        self.charset = self.viewport = False
        self.title = ""
        self.in_title = False
        self.headings = []          # (cấp, văn bản)
        self.cur_h = None
        self.landmarks = []
        self.imgs_no_alt = 0
        self.th_no_scope = 0
        self.inputs = {}            # id -> type
        self.labels = set()
        self.ids = []
        self.consent_checked = []

    def handle_decl(self, decl):
        if decl.lower() == "doctype html":
            self.doctype = True

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "meta":
            self.charset |= "charset" in a
            self.viewport |= a.get("name") == "viewport"
        elif tag == "title":
            self.in_title = True
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.cur_h = [int(tag[1]), ""]
        elif tag in ("header", "nav", "main", "footer", "aside"):
            self.landmarks.append(tag)
        elif tag == "img" and "alt" not in a:
            self.imgs_no_alt += 1
        elif tag == "th" and "scope" not in a:
            self.th_no_scope += 1
        elif tag in ("input", "select", "textarea") and a.get("type") not in ("hidden", "submit"):
            self.inputs[a.get("id", "?")] = a.get("type", tag)
            if a.get("type") == "checkbox" and "checked" in a:
                self.consent_checked.append(a.get("id"))
        elif tag == "label" and "for" in a:
            self.labels.add(a["for"])

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif self.cur_h and tag == f"h{self.cur_h[0]}":
            self.headings.append((self.cur_h[0], " ".join(self.cur_h[1].split())))
            self.cur_h = None

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.cur_h is not None:
            self.cur_h[1] += data


def check(path):
    c = Checker()
    c.feed(open(path, encoding="utf-8").read())
    res = []

    def ok(cond, msg): res.append(("ĐẠT" if cond else "LỖI", msg))
    ok(c.doctype, "Có <!DOCTYPE html>")
    ok(bool(c.lang), f"Thẻ html có lang (lang=\"{c.lang}\")")
    ok(c.charset and c.viewport, "Có meta charset và meta viewport")
    ok(bool(c.title.strip()), f"Có title: {c.title.strip()[:50]}")
    h1 = [h for h in c.headings if h[0] == 1]
    ok(len(h1) == 1, f"Đúng một h1 (có {len(h1)})")
    jumps = [(a[0], b[0]) for a, b in zip(c.headings, c.headings[1:]) if b[0] > a[0] + 1]
    ok(not jumps, "Cấp tiêu đề không nhảy cóc" + (f" (nhảy {jumps[0][0]} → {jumps[0][1]})" if jumps else ""))
    ok("main" in c.landmarks and "nav" in c.landmarks, f"Có vùng ngữ nghĩa: {', '.join(dict.fromkeys(c.landmarks))}")
    ok(c.imgs_no_alt == 0, f"Mọi img có alt (thiếu {c.imgs_no_alt})")
    ok(c.th_no_scope == 0, f"Mọi th có scope (thiếu {c.th_no_scope})")
    no_label = [i for i in c.inputs if i not in c.labels]
    ok(not no_label, f"Mọi điều khiển form có label ({len(c.inputs)} điều khiển)" + (f"; thiếu: {', '.join(no_label)}" if no_label else ""))
    ok(not c.consent_checked, "Ô đồng ý không đánh dấu sẵn")
    dup = {i for i in c.ids if c.ids.count(i) > 1}
    ok(not dup, "id không trùng lặp" + (f" (trùng: {', '.join(dup)})" if dup else ""))
    return c, res


if __name__ == "__main__":
    total_err = 0
    for p in sys.argv[1:] or ["web/index.html"]:
        c, res = check(p)
        print(f"== {p}")
        for lv, h in c.headings:
            print("   " + "  " * (lv - 1) + f"h{lv} {h[:60]}")
        for st, msg in res:
            print(f"[{st}]  {msg}")
            total_err += st == "LỖI"
    print(f"\nKẾT LUẬN: {'đạt' if total_err == 0 else f'{total_err} lỗi cần sửa'}.")
    sys.exit(1 if total_err else 0)
