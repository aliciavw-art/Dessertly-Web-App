
import streamlit as st
import sqlite3
import hashlib
import json
from pathlib import Path
from datetime import datetime

st.set_page_config(
    page_title="Dessertly",
    page_icon="🍰",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB_NAME = "dessertly.db"
APK_PATH = Path(__file__).parent / "Pair Logic Quest.apk"
IMAGE_DIR = Path(__file__).parent / "images"

CABANG = [
    "Salatiga",
    "Semarang",
    "Ungaran",
    "Ambarawa",
    "Kendal"
]

MENU_DESSERT = {
    "1OF": ("Apple Pie", 15000, "Original"),
    "2OF": ("Banana Cookies", 10000, "Original"),
    "3OF": ("Cheesecake Original", 25000, "Original"),
    "4OF": ("Cupcake Original", 8500, "Original"),
    "5OF": ("Pudding Cup Vanila", 7000, "Original"),

    "1CF": ("Chocolate Brownies", 12000, "Chocolate"),
    "2CF": ("Chocolate Cookies", 10000, "Chocolate"),
    "3CF": ("Chocolate Dessert Box", 25000, "Chocolate"),
    "4CF": ("Chocolate Dubai Chewy Cookie", 22000, "Chocolate"),
    "5CF": ("Chocolate Mochi", 8000, "Chocolate"),

    "1RVF": ("Red Velvet Cookies", 12000, "Red Velvet"),
    "2RVF": ("Red Velvet Cupcake", 10000, "Red Velvet"),
    "3RVF": ("Red Velvet Milk Crepes", 18000, "Red Velvet"),

    "1BVF": ("Blue Velvet Cookies", 12000, "Blue Velvet"),
    "2BVF": ("Blue Velvet Cupcake", 10000, "Blue Velvet"),
    "3BVF": ("Blue Velvet Milk Crepes", 18000, "Blue Velvet"),

    "1CHF": ("Cheese Brownies", 16000, "Cheese"),
    "2CHF": ("Cheese Pudding Cup", 10000, "Cheese"),
    "3CHF": ("Cheese Tart", 15000, "Cheese"),

    "1SCF": ("Salted Caramel Cup", 15000, "Salted Caramel"),
    "2SCF": ("Salted Caramel Cheesecake", 28000, "Salted Caramel"),
    "3SCF": ("Salted Caramel Cookies", 12000, "Salted Caramel"),

    "1MAF": ("Matcha Lava Cake", 10000, "Matcha"),
    "2MAF": ("Matcha Mochi", 12000, "Matcha"),
    "3MAF": ("Matcha Roll Cake", 18000, "Matcha"),

    "1TF": ("Taro Milk Crepes", 18000, "Taro"),
    "2TF": ("Taro Pudding Cup", 9000, "Taro"),
    "3TF": ("Taro Swiss Roll", 16000, "Taro"),

    "1MOF": ("Mocha Cupcake", 10000, "Mocha"),
    "2MOF": ("Mocha Dessert Box", 23000, "Mocha"),
    "3MOF": ("Mocha Mousse Cup", 13000, "Mocha"),

    "1COF": ("Coffee Brownies", 14000, "Coffee"),
    "2COF": ("Coffee Donat", 8000, "Coffee"),
    "3COF": ("Coffee Tiramisu Cup", 20000, "Coffee")
}

KATEGORI = {
    "Original": {
        "emoji": "🍮",
        "deskripsi": "Classic sweetness"
    },
    "Chocolate": {
        "emoji": "🍫",
        "deskripsi": "Rich chocolate moments"
    },
    "Red Velvet": {
        "emoji": "🍓",
        "deskripsi": "Sweet and elegant"
    },
    "Blue Velvet": {
        "emoji": "🫐",
        "deskripsi": "A little blue magic"
    },
    "Cheese": {
        "emoji": "🧀",
        "deskripsi": "Creamy and cheesy"
    },
    "Salted Caramel": {
        "emoji": "🍯",
        "deskripsi": "Sweet with a little salt"
    },
    "Matcha": {
        "emoji": "🍵",
        "deskripsi": "Earthy green goodness"
    },
    "Taro": {
        "emoji": "🍠",
        "deskripsi": "Soft and creamy"
    },
    "Mocha": {
        "emoji": "☕",
        "deskripsi": "Chocolate meets coffee"
    },
    "Coffee": {
        "emoji": "🫘",
        "deskripsi": "A little coffee kick"
    }
}

DONASI = {
    "KARHUTLA": "112233445501",
    "Palestina": "112233445502",
    "Papua": "112233445503",
    "Panti Asuhan": "112233445504",
    "Panti Jompo": "112233445505",
    "Bencana Alam": "112233445506"
}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

:root {
    --cream: #fff8ed;
    --cream-dark: #f4e6d4;
    --pink: #efb8c5;
    --pink-dark: #d98fa6;
    --rose: #f7dce2;
    --peach: #f5c7a9;
    --brown: #72514b;
    --brown-dark: #503833;
    --text: #654b48;
}

.stApp {
    background: #fff9f3;
    color: var(--text);
    font-family: 'Nunito', sans-serif;
}

[data-testid="stHeader"] {
    background: rgba(255,248,237,.96);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f1cbd2 0%, #f8e2dc 55%, #f4e4ce 100%);
    border-right: 1px solid #e5bdc1;
}

[data-testid="stSidebar"] * {
    color: #65433f !important;
}

[data-testid="stSidebar"] h1 {
    color: #65433f !important;
    font-family: 'Playfair Display', serif !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #65433f !important;
}

h1, h2, h3 {
    color: #72514b !important;
    font-family: 'Playfair Display', serif !important;
}

p, label, .stMarkdown {
    color: #654b48;
}

.stButton > button,
.stFormSubmitButton > button {
    background: #e9aabd;
    color: #593d43;
    border: 1px solid #df9bad;
    border-radius: 14px;
    font-weight: 800;
    min-height: 42px;
    transition: .2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #d98fa6;
    color: white;
    border: 1px solid #d98fa6;
}

.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
[data-baseweb="select"] > div {
    background: #fffdf9;
    border: 1px solid #e9c9bd;
    border-radius: 12px;
    color: #654b48;
}

[data-testid="stMetric"] {
    background: #f5e5d2;
    border: 1px solid #e9d1b9;
    border-radius: 18px;
    padding: 18px;
}

[data-testid="stMetricValue"] {
    color: #72514b !important;
    font-weight: 800 !important;
}

[data-testid="stMetricLabel"] {
    color: #80615b !important;
}

[data-testid="stAlert"] {
    border-radius: 14px;
}

hr {
    border-color: #ead4c5;
}

.hero {
    background: linear-gradient(115deg, #f2cbd2, #f8dfd4 55%, #f4e4c9);
    border: 1px solid #e9c7c4;
    padding: 36px;
    border-radius: 26px;
    margin: 12px 0 25px 0;
}

.hero h1 {
    font-size: 2.6rem;
    margin: 0;
    color: #694943 !important;
}

.hero p {
    font-size: 1.05rem;
    margin-top: 10px;
    color: #765750;
}

.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.65rem;
    color: #72514b;
    margin: 20px 0 12px 0;
}

.category-card {
    background: #f4e5d5;
    border: 1px solid #e8d0bd;
    border-radius: 18px;
    padding: 13px;
    text-align: center;
    min-height: 105px;
}

.category-emoji {
    font-size: 1.8rem;
}

.category-name {
    font-weight: 800;
    color: #72514b;
    font-size: .9rem;
}

.product-card {
    background: #fffdf9;
    border: 1px solid #ead8c9;
    border-radius: 18px;
    padding: 12px;
    margin-bottom: 8px;
    box-shadow: 0 5px 16px rgba(110,75,65,.07);
}

.product-name {
    font-size: 1.05rem;
    font-weight: 800;
    color: #72514b;
    margin-top: 8px;
}

.product-category {
    font-size: .85rem;
    color: #a17e73;
}

.product-price {
    font-size: 1.05rem;
    font-weight: 800;
    color: #c4778d;
    margin-top: 8px;
}

.game-box {
    background: linear-gradient(120deg, #f2cbd2, #f7dfd3, #f4e5d1);
    border: 1px solid #e7c2c4;
    border-radius: 24px;
    padding: 28px;
    text-align: center;
}

.game-box h2 {
    color: #694943 !important;
}

.small-note {
    color: #98776d;
    font-size: .88rem;
}
</style>
"""


def pasang_css():
    st.markdown(CSS, unsafe_allow_html=True)


def tampilkan_foto(kode, nama):
    path_foto = IMAGE_DIR / f"{kode}.jpg"

    if path_foto.exists():
        st.image(
            str(path_foto),
            use_container_width=True,
            caption=nama
        )
    else:
        st.warning(f"Foto {nama} tidak ditemukan: {kode}.jpg")


def koneksi_db():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


def siapkan_database():
    with koneksi_db() as conn:
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                nama TEXT NOT NULL
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                tanggal TEXT NOT NULL,
                detail TEXT NOT NULL,
                cabang TEXT NOT NULL,
                metode_terima TEXT NOT NULL,
                metode_bayar TEXT NOT NULL,
                total INTEGER NOT NULL,
                status TEXT NOT NULL
            )
        """)

        conn.commit()


def rupiah(angka):
    return "Rp" + format(int(angka), ",").replace(",", ".")


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def daftar_akun(username, password, nama):
    try:
        with koneksi_db() as conn:
            conn.execute(
                """
                INSERT INTO users (username, password_hash, nama)
                VALUES (?, ?, ?)
                """,
                (username, hash_password(password), nama)
            )
            conn.commit()

        return True, "Akun berhasil dibuat."

    except sqlite3.IntegrityError:
        return False, "Username sudah digunakan."


def cek_login(username, password):
    with koneksi_db() as conn:
        row = conn.execute(
            """
            SELECT nama FROM users
            WHERE username = ? AND password_hash = ?
            """,
            (username, hash_password(password))
        ).fetchone()

    return row[0] if row else None


def halaman_auth():
    st.markdown(
        """
        <div class="hero">
            <h1>🍰 Dessertly</h1>
            <p>A little sweetness in every bite.</p>
            <p>Temukan dessert favoritmu dan buat harimu lebih manis.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    tab_login, tab_daftar = st.tabs(["♡ Login", "♡ Buat Akun"])

    with tab_login:
        st.subheader("Welcome back!")

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            masuk = st.form_submit_button("Login", use_container_width=True)

        if masuk:
            nama = cek_login(username.strip(), password)

            if nama:
                st.session_state.login = True
                st.session_state.username = username.strip()
                st.session_state.nama = nama
                st.session_state.keranjang = {}
                st.session_state.halaman = "Beranda"
                st.session_state.menu_navigasi = "Beranda"
                st.rerun()
            else:
                st.error("Username atau password salah.")

    with tab_daftar:
        st.subheader("Create your account")

        with st.form("daftar_form"):
            nama = st.text_input("Nama lengkap")
            username = st.text_input("Buat username")
            password = st.text_input("Buat password", type="password")
            ulangi = st.text_input("Ulangi password", type="password")
            daftar = st.form_submit_button("Daftar", use_container_width=True)

        if daftar:
            if not nama.strip() or not username.strip() or not password:
                st.error("Semua kolom harus diisi.")
            elif len(username.strip()) < 3:
                st.error("Username minimal 3 karakter.")
            elif len(password) < 6:
                st.error("Password minimal 6 karakter.")
            elif password != ulangi:
                st.error("Konfirmasi password tidak sama.")
            else:
                berhasil, pesan = daftar_akun(
                    username.strip(),
                    password,
                    nama.strip()
                )

                if berhasil:
                    st.success(pesan)
                    st.info("Silakan masuk melalui tab Login.")
                else:
                    st.error(pesan)


def inisialisasi_session():
    defaults = {
        "login": False,
        "username": "",
        "nama": "",
        "keranjang": {},
        "halaman": "Beranda",
        "kategori_aktif": None,
        "data_checkout": None,
        "pesanan_selesai": 0,
        "menu_navigasi": "Beranda"
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def navigasi_sidebar():
    st.session_state.halaman = st.session_state.menu_navigasi
    st.session_state.kategori_aktif = None


def logout():
    st.session_state.login = False
    st.session_state.username = ""
    st.session_state.nama = ""
    st.session_state.keranjang = {}
    st.session_state.data_checkout = None
    st.session_state.kategori_aktif = None
    st.session_state.halaman = "Beranda"
    st.session_state.menu_navigasi = "Beranda"


def kembali_ke_beranda():
    st.session_state.halaman = "Beranda"
    st.session_state.menu_navigasi = "Beranda"
    st.session_state.kategori_aktif = None


def buka_mini_game():
    st.session_state.halaman = "Mini Game"
    st.session_state.menu_navigasi = "Mini Game"
    st.session_state.kategori_aktif = None


def tampilkan_produk(kode, data):
    nama, harga, kategori = data
    emoji = KATEGORI[kategori]["emoji"]

    st.markdown('<div class="product-card">', unsafe_allow_html=True)

    tampilkan_foto(kode, nama)

    st.markdown(
        f"""
        <div class="product-name">{nama}</div>
        <div class="product-category">{emoji} {kategori}</div>
        <div class="product-price">{rupiah(harga)}</div>
        """,
        unsafe_allow_html=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

    jumlah = st.number_input(
        "Jumlah",
        min_value=0,
        max_value=50,
        value=0,
        key=f"jumlah_{kode}"
    )

    if st.button(
        "＋ Tambahkan",
        key=f"add_{kode}",
        use_container_width=True
    ):
        if jumlah > 0:
            st.session_state.keranjang[kode] = (
                st.session_state.keranjang.get(kode, 0) + int(jumlah)
            )
            st.success(f"{nama} berhasil ditambahkan.")
        else:
            st.warning("Masukkan jumlah terlebih dahulu.")


def tampilkan_kategori():
    st.markdown(
        '<div class="section-title">Our Categories ♡</div>',
        unsafe_allow_html=True
    )

    nama_kategori = list(KATEGORI.keys())

    for awal in range(0, len(nama_kategori), 5):
        kolom = st.columns(5)

        for kolom_item, nama in zip(kolom, nama_kategori[awal:awal + 5]):
            with kolom_item:
                data = KATEGORI[nama]

                st.markdown(
                    f"""
                    <div class="category-card">
                        <div class="category-emoji">{data['emoji']}</div>
                        <div class="category-name">{nama}</div>
                        <div class="small-note">{data['deskripsi']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "Lihat Menu",
                    key=f"kategori_{nama}",
                    use_container_width=True
                ):
                    st.session_state.kategori_aktif = nama
                    st.session_state.halaman = "Beranda"
                    st.rerun()


def tampilkan_katalog_kategori(kategori):
    st.divider()

    kolom_judul, kolom_tutup = st.columns([4, 1])

    with kolom_judul:
        st.subheader(
            f"{KATEGORI[kategori]['emoji']} {kategori} Collection"
        )

    with kolom_tutup:
        if st.button("Tutup", key="tutup_katalog"):
            st.session_state.kategori_aktif = None
            st.rerun()

    daftar = [
        (kode, data)
        for kode, data in MENU_DESSERT.items()
        if data[2] == kategori
    ]

    for awal in range(0, len(daftar), 2):
        kolom = st.columns(2)

        for kol, item in zip(kolom, daftar[awal:awal + 2]):
            with kol:
                tampilkan_produk(item[0], item[1])


def halaman_beranda():
    st.markdown(
        f"""
        <div class="hero">
            <h1>Hello, Dessert Lover! ♡</h1>
            <p>Welcome to Dessertly, {st.session_state.nama}.</p>
            <p>A little sweetness in every bite. Temukan dessert favoritmu hari ini.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Dessert Menu", len(MENU_DESSERT))
    col2.metric("Store Branches", len(CABANG))
    col3.metric("Donation Categories", len(DONASI))

    tampilkan_kategori()

    if st.session_state.kategori_aktif:
        tampilkan_katalog_kategori(st.session_state.kategori_aktif)

    st.markdown(
        '<div class="section-title">Best Seller ♡</div>',
        unsafe_allow_html=True
    )

    best_seller = ["3CF", "3OF", "2SCF", "3MAF"]
    cols = st.columns(4)

    for col, kode in zip(cols, best_seller):
        with col:
            nama, harga, kategori = MENU_DESSERT[kode]
            tampilkan_foto(kode, nama)
            st.markdown(f"**{nama}**")
            st.caption(rupiah(harga))


def halaman_keranjang():
    st.title("Your Shopping Bag ♡")

    keranjang = st.session_state.keranjang

    if not keranjang:
        st.info("Keranjang kamu masih kosong.")
        return

    subtotal = 0

    for kode, jumlah in list(keranjang.items()):
        nama, harga, kategori = MENU_DESSERT[kode]
        total = harga * jumlah
        subtotal += total

        col1, col2, col3 = st.columns([3, 1, 1.5])

        with col1:
            st.write(f"**{nama}**")
            st.caption(kategori)

        with col2:
            st.write(f"{jumlah} pcs")

        with col3:
            st.write(rupiah(total))

        if st.button("Hapus item", key=f"hapus_{kode}"):
            del st.session_state.keranjang[kode]
            st.rerun()

    st.divider()
    st.subheader(f"Subtotal: {rupiah(subtotal)}")

    if st.button("Kosongkan Keranjang"):
        st.session_state.keranjang = {}
        st.rerun()

    if st.button("Lanjut ke Checkout", use_container_width=True):
        st.session_state.halaman = "Checkout"
        st.rerun()


def halaman_checkout():
    st.title("Checkout ♡")

    keranjang = st.session_state.keranjang

    if not keranjang:
        st.info("Keranjang masih kosong. Pilih dessert terlebih dahulu.")
        if st.button("Kembali ke Beranda"):
            kembali_ke_beranda()
            st.rerun()
        return

    subtotal = sum(
        MENU_DESSERT[kode][1] * jumlah
        for kode, jumlah in keranjang.items()
    )

    st.write(f"Subtotal belanja: **{rupiah(subtotal)}**")

    with st.form("checkout_form"):
        nama_pembeli = st.text_input(
            "Nama pembeli",
            value=st.session_state.nama
        )

        cabang = st.selectbox("Pilih cabang toko", CABANG)

        member = st.radio(
            "Status member",
            ["Member", "Non-member"],
            horizontal=True
        )

        metode_terima = st.radio(
            "Metode penerimaan",
            ["Antar ke Rumah", "Ambil di Toko"],
            horizontal=True
        )

        alamat = ""
        jarak = 0.0
        ongkir = 0

        if metode_terima == "Antar ke Rumah":
            alamat = st.text_area("Alamat lengkap")

            jarak = st.number_input(
                "Jarak pengiriman (km)",
                min_value=0.0,
                value=1.0,
                step=0.5
            )

            if jarak <= 5:
                tarif = 2000
            elif jarak <= 10:
                tarif = 2500
            else:
                tarif = 3000

            ongkir = int(jarak * tarif)

        metode_bayar = st.radio(
            "Metode pembayaran",
            ["COD", "Digital (Simulasi)"],
            horizontal=True
        )

        lanjut = st.form_submit_button(
            "Lanjut ke Konfirmasi Pesanan",
            use_container_width=True
        )

    if lanjut:
        if not nama_pembeli.strip():
            st.error("Nama pembeli harus diisi.")
            return

        if metode_terima == "Antar ke Rumah":
            if not alamat.strip() or jarak <= 0:
                st.error("Alamat dan jarak pengiriman harus diisi.")
                return

        if member == "Member":
            diskon = (
                int(subtotal * 0.25)
                if subtotal > 300000
                else int(subtotal * 0.10)
            )
        else:
            diskon = 0

        total = subtotal - diskon + ongkir

        st.session_state.data_checkout = {
            "nama_pembeli": nama_pembeli.strip(),
            "cabang": cabang,
            "member": member,
            "metode_terima": metode_terima,
            "alamat": alamat,
            "jarak": jarak,
            "ongkir": ongkir,
            "metode_bayar": metode_bayar,
            "subtotal": subtotal,
            "diskon": diskon,
            "total": total
        }

        st.session_state.halaman = "Konfirmasi Pesanan"
        st.rerun()

    if st.button("Kembali ke Keranjang"):
        st.session_state.halaman = "Beranda"
        st.session_state.menu_navigasi = "Keranjang"
        st.rerun()


def halaman_konfirmasi():
    st.title("Order Confirmation ♡")

    data = st.session_state.data_checkout

    if not data or not st.session_state.keranjang:
        st.info("Belum ada pesanan untuk dikonfirmasi.")
        st.session_state.halaman = "Beranda"
        return

    st.write(f"Nama: **{data['nama_pembeli']}**")
    st.write(f"Cabang: **{data['cabang']}**")
    st.write(f"Status member: **{data['member']}**")
    st.write(f"Penerimaan: **{data['metode_terima']}**")

    if data["metode_terima"] == "Antar ke Rumah":
        st.write(f"Alamat: {data['alamat']}")
        st.write(f"Jarak: {data['jarak']} km")

    st.write(f"Pembayaran: **{data['metode_bayar']}**")

    st.divider()
    st.subheader("Detail Pesanan")

    for kode, jumlah in st.session_state.keranjang.items():
        nama, harga, kategori = MENU_DESSERT[kode]
        st.write(
            f"- {nama} × {jumlah} = {rupiah(harga * jumlah)}"
        )

    st.divider()

    st.write(f"Subtotal: {rupiah(data['subtotal'])}")
    st.write(f"Diskon: {rupiah(data['diskon'])}")
    st.write(f"Ongkos kirim: {rupiah(data['ongkir'])}")

    st.markdown(f"### Total pesanan: {rupiah(data['total'])}")

    st.divider()
    st.subheader("Share a Little Kindness ♡")

    pilihan_donasi = st.radio(
        "Apakah kamu ingin berdonasi?",
        ["Tidak berdonasi", "Ya, saya ingin berdonasi"],
        key="pilihan_donasi"
    )

    kategori_donasi = "-"
    nominal_donasi = 0
    rekening_donasi = "-"

    if pilihan_donasi == "Ya, saya ingin berdonasi":
        kategori_donasi = st.selectbox(
            "Kategori donasi",
            list(DONASI.keys()),
            key="kategori_donasi"
        )

        rekening_donasi = DONASI[kategori_donasi]

        st.info(
            f"Nomor rekening contoh {kategori_donasi}: "
            f"{rekening_donasi}. "
            "Ini hanya simulasi, bukan rekening pembayaran sungguhan."
        )

        nominal_donasi = st.number_input(
            "Nominal donasi",
            min_value=10000,
            value=10000,
            step=5000,
            key="nominal_donasi"
        )

    total_akhir = data["total"] + int(nominal_donasi)

    st.divider()
    st.write(f"Total pesanan: {rupiah(data['total'])}")
    st.write(f"Donasi: {rupiah(nominal_donasi)}")
    st.markdown(f"### Total akhir: {rupiah(total_akhir)}")

    setuju = st.checkbox(
        "Saya sudah memeriksa detail pesanan dan ingin mengonfirmasi."
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "Konfirmasi Pesanan",
            disabled=not setuju,
            use_container_width=True
        ):
            detail_donasi = {
                "kategori": kategori_donasi,
                "nominal": int(nominal_donasi),
                "rekening_dummy": rekening_donasi
            }

            detail = {
                "pembeli": data["nama_pembeli"],
                "items": [
                    {
                        "kode": kode,
                        "nama": MENU_DESSERT[kode][0],
                        "jumlah": jumlah,
                        "harga_satuan": MENU_DESSERT[kode][1]
                    }
                    for kode, jumlah in st.session_state.keranjang.items()
                ],
                "subtotal": data["subtotal"],
                "diskon": data["diskon"],
                "ongkir": data["ongkir"],
                "donasi": detail_donasi,
                "total_akhir": total_akhir
            }

            with koneksi_db() as conn:
                conn.execute(
                    """
                    INSERT INTO orders
                    (username, tanggal, detail, cabang, metode_terima,
                     metode_bayar, total, status)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        st.session_state.username,
                        datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
                        json.dumps(detail, ensure_ascii=False),
                        data["cabang"],
                        data["metode_terima"],
                        data["metode_bayar"],
                        total_akhir,
                        "Berhasil"
                    )
                )
                conn.commit()

            st.session_state.pesanan_selesai = total_akhir
            st.session_state.keranjang = {}
            st.session_state.data_checkout = None
            st.session_state.halaman = "Pesanan Berhasil"
            st.rerun()

    with col2:
        if st.button("Batalkan Pesanan", use_container_width=True):
            st.session_state.keranjang = {}
            st.session_state.data_checkout = None
            kembali_ke_beranda()
            st.rerun()


def halaman_berhasil():
    st.markdown(
        """
        <div class="hero">
            <h1>Order Completed! ♡</h1>
            <p>Terima kasih sudah memesan di Dessertly.</p>
            <p>Semoga harimu semakin manis!</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.success(
        f"Pesanan berhasil disimpan. Total pembayaran: "
        f"{rupiah(st.session_state.pesanan_selesai)}"
    )

    st.markdown(
        """
        <div class="game-box">
            <div style="font-size:3.5rem;">🧩 🎮</div>
            <h2>Mau main game sambil menunggu pesanan?</h2>
            <p>
                Mainkan Pair Logic Quest, game puzzle Android
                untuk mengisi waktu luang.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        st.button(
            "🎮 Ya, Main Game",
            use_container_width=True,
            on_click=buka_mini_game
        )

    with col2:
        st.button(
            "Tidak, Kembali ke Beranda",
            use_container_width=True,
            on_click=kembali_ke_beranda
        )


def halaman_game():
    st.title("Mini Game ♡")

    st.markdown(
        """
        <div class="game-box">
            <div style="font-size:4rem;">🧩 🎮</div>
            <h2>Pair Logic Quest</h2>
            <p>A little game while waiting for your sweet treats!</p>
            <p>
                Mainkan Pair Logic Quest, game puzzle Android
                sembari menunggu pesanan kamu selesai.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    if APK_PATH.exists():
        st.download_button(
            label="⬇ Download Pair Logic Quest APK",
            data=APK_PATH.read_bytes(),
            file_name="Pair Logic Quest.apk",
            mime="application/vnd.android.package-archive",
            use_container_width=True
        )

        st.success("File APK siap diunduh.")
    else:
        st.error(
            "File APK belum ditemukan. "
            "Pastikan Pair Logic Quest.apk berada satu folder dengan app.py."
        )

    st.caption(
        "Setelah diunduh melalui HP Android, buka file APK "
        "dan ikuti petunjuk pemasangan Android."
    )


def halaman_riwayat_pembelian():
    st.title("Purchase History ♡")

    with koneksi_db() as conn:
        riwayat = conn.execute(
            """
            SELECT tanggal, detail, cabang, metode_terima,
                   metode_bayar, total, status
            FROM orders
            WHERE username = ?
            ORDER BY id DESC
            """,
            (st.session_state.username,)
        ).fetchall()

    if not riwayat:
        st.info("Belum ada riwayat pembelian.")
        return

    for nomor, row in enumerate(riwayat, start=1):
        tanggal, detail_json, cabang, terima, bayar, total, status = row
        detail = json.loads(detail_json)

        with st.expander(
            f"Pesanan #{nomor} • {tanggal} • {rupiah(total)}"
        ):
            st.write(f"Status: {status}")
            st.write(f"Cabang: {cabang}")
            st.write(f"Metode penerimaan: {terima}")
            st.write(f"Metode pembayaran: {bayar}")

            for item in detail.get("items", []):
                st.write(
                    f"- {item['nama']} × {item['jumlah']} "
                    f"= {rupiah(item['harga_satuan'] * item['jumlah'])}"
                )

            st.write(f"Subtotal: {rupiah(detail.get('subtotal', 0))}")
            st.write(f"Diskon: {rupiah(detail.get('diskon', 0))}")
            st.write(f"Ongkir: {rupiah(detail.get('ongkir', 0))}")

            donasi = detail.get("donasi", {})
            st.write(
                f"Donasi: {rupiah(donasi.get('nominal', 0))}"
            )

            st.markdown(f"**Total akhir: {rupiah(total)}**")


def halaman_riwayat_donasi():
    st.title("Donation History ♡")

    with koneksi_db() as conn:
        riwayat = conn.execute(
            """
            SELECT tanggal, detail, total, status
            FROM orders
            WHERE username = ?
            ORDER BY id DESC
            """,
            (st.session_state.username,)
        ).fetchall()

    daftar_donasi = []

    for row in riwayat:
        tanggal, detail_json, total, status = row

        try:
            detail = json.loads(detail_json)
            data_donasi = detail.get("donasi", {})
            nominal = int(data_donasi.get("nominal", 0))

            if nominal > 0:
                daftar_donasi.append({
                    "tanggal": tanggal,
                    "kategori": data_donasi.get("kategori", "-"),
                    "nominal": nominal,
                    "status": status
                })
        except (json.JSONDecodeError, TypeError, ValueError):
            continue

    if not daftar_donasi:
        st.info("Belum ada riwayat donasi.")
        return

    total_donasi = sum(item["nominal"] for item in daftar_donasi)

    col1, col2 = st.columns(2)
    col1.metric("Jumlah Donasi", len(daftar_donasi))
    col2.metric("Total Donasi", rupiah(total_donasi))

    st.divider()

    for nomor, item in enumerate(daftar_donasi, start=1):
        with st.expander(
            f"Donasi #{nomor} • {item['tanggal']} • "
            f"{rupiah(item['nominal'])}"
        ):
            st.write(f"Kategori: **{item['kategori']}**")
            st.write(f"Nominal: **{rupiah(item['nominal'])}**")
            st.write(f"Status transaksi: **{item['status']}**")

    st.caption(
        "Riwayat donasi ini merupakan catatan transaksi simulasi di aplikasi."
    )


def main():
    pasang_css()
    siapkan_database()
    inisialisasi_session()

    if not st.session_state.login:
        halaman_auth()
        return

    with st.sidebar:
        st.markdown(
            """
            <div style="text-align:center;padding:12px 0;">
                <div style="font-size:2.4rem;">🍰</div>
                <h1 style="font-size:1.8rem;">Dessertly</h1>
                <p style="font-size:.9rem;">Sweet moments, sweet memories.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write(f"Halo, **{st.session_state.nama}** ♡")

        daftar_menu = [
            "Beranda",
            "Keranjang",
            "Riwayat Donasi",
            "Riwayat Pembelian",
            "Mini Game"
        ]

        menu = st.radio(
            "MENU",
            daftar_menu,
            key="menu_navigasi",
            on_change=navigasi_sidebar,
            disabled=st.session_state.halaman in [
                "Checkout",
                "Konfirmasi Pesanan"
            ]
        )

        st.divider()

        st.button(
            "Logout",
            use_container_width=True,
            on_click=logout
        )

    halaman = st.session_state.halaman

    if halaman == "Checkout":
        halaman_checkout()

    elif halaman == "Konfirmasi Pesanan":
        halaman_konfirmasi()

    elif halaman == "Pesanan Berhasil":
        halaman_berhasil()

    else:
        if halaman == "Beranda":
            halaman_beranda()

        elif halaman == "Keranjang":
            halaman_keranjang()

        elif halaman == "Riwayat Donasi":
            halaman_riwayat_donasi()

        elif halaman == "Riwayat Pembelian":
            halaman_riwayat_pembelian()

        elif halaman == "Mini Game":
            halaman_game()


if __name__ == "__main__":
    main()
