# =====================================================================
# BOT CẢNH BÁO NQ 205 - MÃ NGUỒN DUY NHẤT (crawler.py)
# Phần 1 (ngay dưới đây): CẤU HÌNH. Đây là phần bạn tự sửa.
# Phần 2 (từ dòng "PHẦN XỬ LÝ"): logic của bot, không cần sửa.
# Token và Chat ID KHÔNG ghi vào file này, mà khai báo ở GitHub Secrets.
# =====================================================================


XA = ["Lục Yên", "Lâm Thượng", "Khánh Hòa", "Tân Lĩnh", "Phúc Lợi", "Cảm Nhân",
      "Bảo Ái", "Mường Lai", "Thác Bà", "Yên Bình", "Yên Thành"]

# Tên dễ trùng nghĩa/trùng nơi khác: chỉ nhận khi bài có thêm "Lào Cai" hoặc "Yên Bái"
XA_DE_NHAM = ["Khánh Hòa", "Phúc Lợi", "Cảm Nhân", "Bảo Ái", "Yên Bình", "Yên Thành", "Tân Lĩnh", "Lâm Thượng"]
TINH = ["Lào Cai", "Yên Bái"]

def _k(s):
    return [x.strip() for x in s.split(";") if x.strip()]

NHOM_NQ205 = {
 "Trẻ em": _k("trẻ em bị bạo hành; bạo hành trẻ; xâm hại trẻ em; trẻ bị đánh; trẻ bị bỏ rơi; trẻ em không được đi học; bạo lực học đường; trẻ bị xâm hại; lao động trẻ em; trẻ em lang thang; không được khai sinh; trẻ bị ngược đãi"),
 "Người cao tuổi": _k("người già bị bỏ rơi; cụ già bị ngược đãi; người cao tuổi bị đánh; chiếm đoạt tài sản người già; không chăm sóc cha mẹ già; cụ già sống một mình; người già bị bạo hành"),
 "Người khuyết tật": _k("người khuyết tật bị ngược đãi; người tàn tật không được trợ cấp; bỏ mặc người khuyết tật; xâm phạm quyền người khuyết tật; người khuyết tật bị bạo hành"),
 "Phụ nữ mang thai, nuôi con nhỏ": _k("phụ nữ bị bạo hành; phụ nữ mang thai bị đánh; bạo lực gia đình; phụ nữ bị xâm hại; phụ nữ bị bỏ rơi; mang thai bị sa thải; bị ép nghỉ việc"),
 "Người dân tộc thiểu số": _k("người dân tộc thiểu số bị xâm hại; tranh chấp đất của đồng bào; không được hưởng chính sách; miệt thị; phân biệt đối xử"),
 "Nhóm yếu thế khác": _k("không được cấp căn cước; chiếm đoạt tài sản người tâm thần; người mất năng lực bị lừa; lợi dụng người bệnh tâm thần; giao dịch trái pháp luật; hộ nghèo bị xâm phạm; bảo trợ xã hội"),
 "Đầu tư công": _k("đầu tư công; công trình công; xuống cấp; công trình hư hỏng; chậm tiến độ; đội vốn; thất thoát vốn; lãng phí ngân sách; dự án bỏ hoang; công trình không bảo đảm chất lượng; sập công trình; nứt công trình; công trình nguy hiểm; đấu thầu sai phạm; vi phạm đấu thầu; nghiệm thu sai quy định"),
 "Đất đai, tài nguyên, tài sản công": _k("đất công; tranh chấp đất; giao đất trái phép; cho thuê đất trái quy định; sử dụng đất trái phép; phân lô bán nền; san gạt trái phép; khai thác khoáng sản trái phép; khai thác cát trái phép; khai thác sỏi trái phép; khai thác đá trái phép; mỏ trái phép; phá rừng; lấn chiếm; đất rừng; tài sản công"),
 "Môi trường": _k("ô nhiễm; khói bụi; bụi mù; bụi trắng; nước thải; xả thải; khí thải; chất thải; rác thải; bãi rác; nước bẩn; mùi hôi; sạt lở; hủy hoại môi trường; suy thoái môi trường"),
 "Di sản văn hóa": _k("di sản văn hóa; di tích; cổ vật; danh lam thắng cảnh; khu bảo tồn"),
 "An toàn thực phẩm, dược phẩm": _k("thực phẩm bẩn; không rõ nguồn gốc; thực phẩm giả; ngộ độc thực phẩm; an toàn thực phẩm; chế biến bẩn; mất vệ sinh; hết hạn; thuốc giả; dược phẩm giả; thuốc kém chất lượng; thuốc bị thu hồi; mỹ phẩm giả; thực phẩm chức năng giả; hóa chất độc hại"),
 "Người tiêu dùng": _k("người tiêu dùng; hàng giả; hàng nhái; hàng kém chất lượng; sản phẩm lỗi; quảng cáo sai sự thật; lừa dối khách hàng; gian lận thương mại; thu phí trái quy định; ép mua hàng; dịch vụ lừa đảo; chiếm đoạt tiền; khách hàng tố cáo; bị lừa mua hàng"),
}

NHOM_DIA_BAN = _k("an ninh trật tự; vi phạm pháp luật; khiếu kiện; kêu oan; tai nạn giao thông; án mạng; ma túy; lừa đảo; tụ tập đông người; đình công; sập nhà; chết đuối; chết người; treo cổ; hỏa hoạn; sập hầm; tệ nạn xã hội; tín dụng đen")

# CÁCH A - chỉ cần tên miền (không có https://, không có dấu /). Bot tìm qua Google News.
TRANG_BAO = ["baolaocai.vn", "nhandan.vn", "cand.com.vn", "kiemsat.vn"]
# CÁCH B - RSS trực tiếp: "Tên bạn đặt": "đường dẫn RSS". Dòng nào không cần thì xóa hoặc thêm # đầu dòng.
RSS = {
 "VnExpress": "https://vnexpress.net/rss/thoi-su.rss",
 "VnExpress Pháp luật": "https://vnexpress.net/rss/phap-luat.rss",
 "Tuổi Trẻ": "https://tuoitre.vn/rss/thoi-su.rss",
}

SO_NGAY = 3          # chỉ lấy bài đăng trong N ngày gần nhất
TOI_DA_TIN = 20      # số tin tối đa mỗi lần gửi


# ===================== PHẦN XỬ LÝ - KHÔNG CẦN SỬA =====================
import calendar, hashlib, html, json, os, re, sys, time, unicodedata
from datetime import datetime, timedelta, timezone
from urllib.parse import quote

VN = timezone(timedelta(hours=7))
STATE = "da_gui.json"

def chuan(s):
    s = unicodedata.normalize("NFC", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).lower()
    # thống nhất cách đặt dấu: hoà/hòa, hoả/hỏa, tuý/túy
    for a, b in (("oà","òa"),("oá","óa"),("oả","ỏa"),("uý","úy"),("uỷ","ủy")):
        s = s.replace(a, b)
    return " ".join(s.split())

def co(tu, text):
    return re.search(r"(?<!\w)" + re.escape(chuan(tu)) + r"(?!\w)", text) is not None

def phan_loai(tieu_de, tom_tat=""):
    """Trả về (địa bàn, dấu hiệu, nhóm) nếu bài đạt CẢ HAI điều kiện, ngược lại None."""
    t = chuan(tieu_de + " . " + tom_tat)
    co_tinh = any(co(x, t) for x in TINH)
    xa = [x for x in XA
          if co(x, t) and (x not in XA_DE_NHAM or co_tinh)]
    if not xa:
        return None
    dau_hieu, nhom = [], []
    for ten, ds in NHOM_NQ205.items():
        trung = [k for k in ds if co(k, t)]
        if trung:
            dau_hieu += trung
            nhom.append(ten)
    nam_dia_ban = [k for k in NHOM_DIA_BAN if co(k, t)]
    if nam_dia_ban:
        dau_hieu += nam_dia_ban
        nhom.append("Nắm địa bàn")
    return (xa, dau_hieu, nhom) if dau_hieu else None

def nguon_tin():
    def gg(q):
        return ("https://news.google.com/rss/search?q=" + quote(f"{q} when:{SO_NGAY}d")
                + "&hl=vi&gl=VN&ceid=VN:vi")
    for x in XA:
        yield "Google News", gg(f'"{x}" ("Lào Cai" OR "Yên Bái")')
    for site in TRANG_BAO:
        yield site, gg(f'site:{site} "Lào Cai"')
    yield from RSS.items()

def thu_thap():
    import feedparser, requests
    bai, loi = [], []
    for ten, url in nguon_tin():
        try:
            r = requests.get(url, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
            r.raise_for_status()
            feed = feedparser.parse(r.content)
            if feed.bozo and not feed.entries:
                raise ValueError("không đọc được RSS")
        except Exception as e:
            print("LỖI", ten, "|", url, "|", e, flush=True)
            loi.append(ten)
            continue
        print("OK", ten, "|", len(feed.entries), "bài", flush=True)
        for e in feed.entries:
            tg = e.get("published_parsed")
            ts = calendar.timegm(tg) if tg else time.time()
            if time.time() - ts > SO_NGAY * 86400:
                continue
            bai.append(dict(nguon=ten, tieu_de=e.get("title", ""), tom_tat=e.get("summary", ""),
                            link=e.get("link", ""), ts=ts))
        time.sleep(1)
    return bai, loi

def ma(b):
    goc = re.sub(r"\s+-\s+[^-]+$", "", b["tieu_de"])  # bỏ tên báo ở cuối
    return hashlib.sha1(chuan(goc).encode()).hexdigest()

def soan(b):
    xa, dh, nhom = b["kq"]
    tt = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", b["tom_tat"])).split())
    dong = ["🚨 RÀ SOÁT VỤ VIỆC " + ("CÓ DẤU HIỆU THUỘC NQ 205" if nhom != ["Nắm địa bàn"] else "NẮM ĐỊA BÀN"),
            f"📡 Nguồn: {b['nguon']}",
            "⏰ Đăng lúc: " + datetime.fromtimestamp(b["ts"], VN).strftime("%d/%m/%Y %H:%M"),
            "📍 Địa bàn: " + ", ".join(xa),
            "🗂 Nhóm: " + ", ".join(nhom),
            "🔍 Dấu hiệu: " + ", ".join(dh[:8]),
            "📰 Tiêu đề: " + b["tieu_de"]]
    # Tóm tắt của Google News chỉ lặp lại tiêu đề nên bỏ qua
    if tt and "news.google.com" not in b["link"]:
        dong.append("📝 Tóm tắt: " + tt[:300])
    dong.append("🔗 " + b["link"])
    return "\n\n".join(dong)[:4000]

def gui(text):
    import requests
    token = os.environ["TELEGRAM_TOKEN"]
    for chat in os.environ["TELEGRAM_CHAT_ID"].split(","):
        r = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", timeout=30,
                          data={"chat_id": chat.strip(), "text": text})
        if not r.ok:
            # không in URL để tránh lộ token
            raise RuntimeError(f"Telegram báo lỗi {r.status_code}: {r.text}")
        time.sleep(1.5)

def main():
    try:
        with open(STATE, encoding="utf-8") as f:
            da_gui = json.load(f)
    except FileNotFoundError:
        da_gui = {}
    bai, loi = thu_thap()
    moi = {}
    for b in sorted(bai, key=lambda x: -x["ts"]):
        kq = phan_loai(b["tieu_de"], b["tom_tat"])
        k = ma(b)
        if kq and k not in da_gui and k not in moi:
            b["kq"] = kq
            moi[k] = b
    chon = list(moi.items())[:TOI_DA_TIN]
    for k, b in chon:
        gui(soan(b))
        da_gui[k] = time.time()
        with open(STATE, "w", encoding="utf-8") as f:
            json.dump(da_gui, f)
    ghi_chu = f"\n⚠️ Không đọc được {len(loi)} nguồn: {', '.join(sorted(set(loi)))}" if loi else ""
    if not moi:
        gui("Hôm nay không phát hiện thông tin mới thuộc phạm vi rà soát." + ghi_chu)
    else:
        con = len(moi) - len(chon)
        gui(f"✅ Đã gửi {len(chon)} tin." + (f" Còn {con} tin sẽ gửi ở lần sau." if con else "") + ghi_chu)
    da_gui = {k: v for k, v in da_gui.items() if time.time() - v < 60 * 86400}
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(da_gui, f)

if __name__ == "__main__":
    main()
