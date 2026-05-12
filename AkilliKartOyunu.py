import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QListWidget, QListWidgetItem, QGridLayout,
    QGroupBox, QMessageBox, QComboBox, QTableWidget, QTableWidgetItem,
    QSplitter, QFrame, QScrollArea, QDialog, QTextEdit, QTabWidget,
    QProgressBar, QStackedWidget
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QColor, QPalette

from models import OyunYonetici, Sporcu, Futbolcu, Basketbolcu, Voleybolcu

RENK = {
    "arka": "#1a1a2e",
    "panel": "#16213e",
    "kart": "#0f3460",
    "vurgu": "#e94560",
    "yesil": "#4ade80",
    "sari": "#facc15",
    "turuncu": "#fb923c",
    "metin": "#e2e8f0",
    "ikincil": "#94a3b8",
    "futbol": "#22c55e",
    "basket": "#f97316",
    "voley": "#a855f7",
}

BRANS_RENK = {
    "Futbolcu": RENK["futbol"],
    "Basketbolcu": RENK["basket"],
    "Voleybolcu": RENK["voley"],
}

BRANS_EMOJI = {
    "Futbolcu": "⚽",
    "Basketbolcu": "🏀",
    "Voleybolcu": "🏐",
}

STILSAYFASI = f"""
QMainWindow, QWidget {{
    background-color: {RENK['arka']};
    color: {RENK['metin']};
    font-family: 'Segoe UI', Arial, sans-serif;
}}
QGroupBox {{
    border: 1px solid {RENK['kart']};
    border-radius: 8px;
    margin-top: 10px;
    padding: 8px;
    background-color: {RENK['panel']};
    font-weight: bold;
    color: {RENK['metin']};
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px;
    color: {RENK['sari']};
}}
QPushButton {{
    background-color: {RENK['vurgu']};
    color: white;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    font-size: 13px;
    font-weight: bold;
}}
QPushButton:hover {{
    background-color: #c73652;
}}
QPushButton:disabled {{
    background-color: #444;
    color: #888;
}}
QPushButton#btnYesil {{
    background-color: #16a34a;
}}
QPushButton#btnYesil:hover {{
    background-color: #15803d;
}}
QPushButton#btnMavi {{
    background-color: #2563eb;
}}
QPushButton#btnMavi:hover {{
    background-color: #1d4ed8;
}}
QListWidget {{
    background-color: {RENK['panel']};
    border: 1px solid {RENK['kart']};
    border-radius: 6px;
    padding: 4px;
    color: {RENK['metin']};
}}
QListWidget::item {{
    padding: 6px;
    border-radius: 4px;
    margin: 2px;
}}
QListWidget::item:selected {{
    background-color: {RENK['kart']};
    border: 1px solid {RENK['vurgu']};
}}
QListWidget::item:hover {{
    background-color: #1e3a5f;
}}
QLabel {{
    color: {RENK['metin']};
}}
QComboBox {{
    background-color: {RENK['panel']};
    border: 1px solid {RENK['kart']};
    border-radius: 6px;
    padding: 6px;
    color: {RENK['metin']};
    font-size: 13px;
}}
QTableWidget {{
    background-color: {RENK['panel']};
    border: 1px solid {RENK['kart']};
    border-radius: 6px;
    gridline-color: {RENK['kart']};
    color: {RENK['metin']};
}}
QTableWidget::item {{
    padding: 4px;
}}
QHeaderView::section {{
    background-color: {RENK['kart']};
    color: {RENK['sari']};
    padding: 6px;
    border: none;
    font-weight: bold;
}}
QProgressBar {{
    border: 1px solid {RENK['kart']};
    border-radius: 4px;
    background-color: {RENK['panel']};
    text-align: center;
    color: white;
    font-size: 11px;
}}
QProgressBar::chunk {{
    background-color: {RENK['yesil']};
    border-radius: 3px;
}}
QTabWidget::pane {{
    border: 1px solid {RENK['kart']};
    background-color: {RENK['panel']};
    border-radius: 6px;
}}
QTabBar::tab {{
    background-color: {RENK['kart']};
    color: {RENK['ikincil']};
    padding: 8px 16px;
    border-radius: 4px 4px 0 0;
    margin-right: 2px;
}}
QTabBar::tab:selected {{
    background-color: {RENK['vurgu']};
    color: white;
}}
QScrollBar:vertical {{
    background-color: {RENK['panel']};
    width: 10px;
}}
QScrollBar::handle:vertical {{
    background-color: {RENK['kart']};
    border-radius: 5px;
}}
"""

# KART DETAY DİYALOĞU

class KartDetayDialog(QDialog):
    def __init__(self, kart_bilgi: dict, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"🃏 {kart_bilgi['ad']} – Detay")
        self.setMinimumWidth(380)
        self.setStyleSheet(STILSAYFASI)
        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        brans = kart_bilgi['brans']
        renk = BRANS_RENK.get(brans, "#fff")
        emoji = BRANS_EMOJI.get(brans, "🏅")

        baslik = QLabel(f"{emoji} {kart_bilgi['ad']}")
        baslik.setFont(QFont("Segoe UI", 16, QFont.Bold))
        baslik.setStyleSheet(f"color: {renk};")
        layout.addWidget(baslik)

        takim_lbl = QLabel(f"🏟  {kart_bilgi['takim']}  |  {brans}")
        takim_lbl.setStyleSheet(f"color: {RENK['ikincil']};")
        layout.addWidget(takim_lbl)

        layout.addWidget(self._ayirac())

        # Enerji barı
        enerji_layout = QHBoxLayout()
        enerji_layout.addWidget(QLabel("⚡ Enerji:"))
        bar = QProgressBar()
        bar.setMaximum(kart_bilgi['max_enerji'])
        bar.setValue(kart_bilgi['enerji'])
        bar.setFormat(f"{kart_bilgi['enerji']} / {kart_bilgi['max_enerji']}")
        if kart_bilgi['kritik']:
            bar.setStyleSheet("QProgressBar::chunk { background-color: #ef4444; }")
        enerji_layout.addWidget(bar)
        layout.addLayout(enerji_layout)

        # Temel bilgiler
        grid = QGridLayout()
        bilgiler = [
            ("⭐ Seviye", str(kart_bilgi['seviye'])),
            ("💪 Dayanıklılık", str(kart_bilgi['dayaniklilik'])),
            ("📊 Deneyim", str(kart_bilgi['deneyim'])),
            ("✅ Kazanma", str(kart_bilgi['kazanma'])),
            ("❌ Kaybetme", str(kart_bilgi['kaybetme'])),
            ("🔁 Kullanım", str(kart_bilgi['kullanim'])),
        ]
        for i, (etiket, deger) in enumerate(bilgiler):
            lbl = QLabel(etiket + ":")
            lbl.setStyleSheet(f"color: {RENK['ikincil']};")
            val = QLabel(deger)
            val.setFont(QFont("Segoe UI", 11, QFont.Bold))
            grid.addWidget(lbl, i // 2, (i % 2) * 2)
            grid.addWidget(val, i // 2, (i % 2) * 2 + 1)
        layout.addLayout(grid)

        layout.addWidget(self._ayirac())

        # Özellikler
        oz_lbl = QLabel("📈 Özellikler:")
        oz_lbl.setFont(QFont("Segoe UI", 11, QFont.Bold))
        oz_lbl.setStyleSheet(f"color: {RENK['sari']};")
        layout.addWidget(oz_lbl)
        for isim, deger in kart_bilgi['ozellikler'].items():
            row = QHBoxLayout()
            row.addWidget(QLabel(f"  {isim}:"))
            val = QLabel(str(deger))
            val.setFont(QFont("Segoe UI", 11, QFont.Bold))
            val.setStyleSheet(f"color: {renk};")
            row.addWidget(val)
            row.addStretch()
            layout.addLayout(row)

        layout.addWidget(self._ayirac())

        # Özel yetenek
        yt_baslik = QLabel("✨ Özel Yetenek:")
        yt_baslik.setFont(QFont("Segoe UI", 11, QFont.Bold))
        yt_baslik.setStyleSheet(f"color: {RENK['sari']};")
        layout.addWidget(yt_baslik)
        yt_isim = QLabel(f"  {kart_bilgi['ozel_yetenek']}")
        yt_isim.setFont(QFont("Segoe UI", 11, QFont.Bold))
        yt_isim.setStyleSheet(f"color: {RENK['turuncu']};")
        layout.addWidget(yt_isim)
        yt_acik = QLabel(f"  {kart_bilgi['yetenek_aciklama']}")
        yt_acik.setStyleSheet(f"color: {RENK['ikincil']};")
        yt_acik.setWordWrap(True)
        layout.addWidget(yt_acik)

        if kart_bilgi['kritik']:
            uyari = QLabel("⚠️  KRİTİK ENERJİ!")
            uyari.setStyleSheet("color: #ef4444; font-weight: bold;")
            layout.addWidget(uyari)

        kapat_btn = QPushButton("Kapat")
        kapat_btn.clicked.connect(self.accept)
        layout.addWidget(kapat_btn)

    def _ayirac(self):
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(f"color: {RENK['kart']};")
        return line

# KART LİSTE ÖĞESİ (özel widget)

def kart_item_olustur(kart_bilgi: dict, aktif_brans: str = None) -> QListWidgetItem:
    """
    aktif_brans verilirse, kartın branşı aktif branşla eşleşmiyorsa
    kart devre dışı bırakılır ve farklı görünür.
    """
    brans = kart_bilgi['brans']
    emoji = BRANS_EMOJI.get(brans, "🏅")
    renk_str = BRANS_RENK.get(brans, "#fff")
    enerji = kart_bilgi['enerji']
    seviye = "⭐" * kart_bilgi['seviye']
    kritik = " ⚠️" if kart_bilgi['kritik'] else ""
    oynanamaz = " [ENERJİSİZ]" if not kart_bilgi['oynanabilir'] else ""

    # ── YENİ: Yanlış branş kontrolü ──
    yanlis_brans = (aktif_brans is not None) and (brans != aktif_brans)
    if yanlis_brans:
        yanlis_brans_notu = " [FARKLI LİG]"
    else:
        yanlis_brans_notu = ""

    metin = (f"{emoji} {kart_bilgi['ad']}{kritik}{oynanamaz}{yanlis_brans_notu}\n"
             f"   {kart_bilgi['takim']} | {seviye} | ⚡{enerji}")
    item = QListWidgetItem(metin)
    item.setData(Qt.UserRole, kart_bilgi)

    if yanlis_brans:
        # Farklı ligden kart: tamamen devre dışı, koyu gri
        item.setForeground(QColor("#444"))
        item.setFlags(item.flags() & ~Qt.ItemIsSelectable & ~Qt.ItemIsEnabled)
    elif not kart_bilgi['oynanabilir']:
        item.setForeground(QColor("#555"))
        item.setFlags(item.flags() & ~Qt.ItemIsSelectable & ~Qt.ItemIsEnabled)
    elif kart_bilgi['kritik']:
        item.setForeground(QColor("#ef4444"))
    else:
        item.setForeground(QColor(renk_str))

    return item

# BAŞLANGIÇ EKRANI

class BaslangicEkrani(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(20)

        baslik = QLabel("🏆 AKILLI SPORCU\nKART LİGİ")
        baslik.setFont(QFont("Segoe UI", 28, QFont.Bold))
        baslik.setAlignment(Qt.AlignCenter)
        baslik.setStyleSheet(f"color: {RENK['vurgu']};")
        layout.addWidget(baslik)

        alt_baslik = QLabel("⚽ 🏀 🏐")
        alt_baslik.setFont(QFont("Segoe UI", 36))
        alt_baslik.setAlignment(Qt.AlignCenter)
        layout.addWidget(alt_baslik)

        ayirac = QLabel("─" * 40)
        ayirac.setAlignment(Qt.AlignCenter)
        ayirac.setStyleSheet(f"color: {RENK['kart']};")
        layout.addWidget(ayirac)

        zorluk_lbl = QLabel("Zorluk Seviyesi:")
        zorluk_lbl.setFont(QFont("Segoe UI", 13))
        zorluk_lbl.setAlignment(Qt.AlignCenter)
        layout.addWidget(zorluk_lbl)

        self.zorluk_combo = QComboBox()
        self.zorluk_combo.addItems(["Kolay", "Orta"])
        self.zorluk_combo.setFixedWidth(200)
        self.zorluk_combo.setStyleSheet(STILSAYFASI)
        combo_container = QHBoxLayout()
        combo_container.addStretch()
        combo_container.addWidget(self.zorluk_combo)
        combo_container.addStretch()
        layout.addLayout(combo_container)

        self.baslat_btn = QPushButton("🎮  OYUNU BAŞLAT")
        self.baslat_btn.setObjectName("btnYesil")
        self.baslat_btn.setFixedWidth(220)
        self.baslat_btn.setFixedHeight(50)
        self.baslat_btn.setFont(QFont("Segoe UI", 14, QFont.Bold))
        btn_container = QHBoxLayout()
        btn_container.addStretch()
        btn_container.addWidget(self.baslat_btn)
        btn_container.addStretch()
        layout.addLayout(btn_container)

        bilgi = QLabel("Kullanıcı vs Bilgisayar  |  24 Sporcu Kartı  |  Çok Turlu Lig")
        bilgi.setAlignment(Qt.AlignCenter)
        bilgi.setStyleSheet(f"color: {RENK['ikincil']};")
        layout.addWidget(bilgi)

# OYUN EKRANI

class OyunEkrani(QWidget):
    def __init__(self, yonetici: OyunYonetici, zorluk: str, parent=None):
        super().__init__(parent)
        self.yonetici = yonetici
        self.zorluk = zorluk
        self._secili_kart = None
        self._bilgisayar_kartlari_gorunsun = False
        self._kart_obj_map = {}
        self._b_kart_obj_map = {}

        self._kart_obj_map = {k.sporcu_adi: k for k in yonetici.kullanici.kart_listesi}
        self._b_kart_obj_map = {k.sporcu_adi: k for k in yonetici.bilgisayar.kart_listesi}

        self._arayuz_kur()
        self._arayuzu_guncelle()

    def _arayuz_kur(self):
        ana = QVBoxLayout(self)
        ana.setSpacing(8)
        ana.setContentsMargins(10, 10, 10, 10)

        # ── Üst bilgi çubuğu ──
        ust = QHBoxLayout()

        self.tur_lbl = QLabel("Tur: 1")
        self.tur_lbl.setFont(QFont("Segoe UI", 13, QFont.Bold))

        self.brans_lbl = QLabel("Branş: ⚽ Futbolcu")
        self.brans_lbl.setFont(QFont("Segoe UI", 13, QFont.Bold))
        self.brans_lbl.setStyleSheet(f"color: {RENK['futbol']};")

        self.k_skor_lbl = QLabel("Sen: 0")
        self.k_skor_lbl.setFont(QFont("Segoe UI", 14, QFont.Bold))
        self.k_skor_lbl.setStyleSheet(f"color: {RENK['yesil']};")

        self.b_skor_lbl = QLabel("Bilgisayar: 0")
        self.b_skor_lbl.setFont(QFont("Segoe UI", 14, QFont.Bold))
        self.b_skor_lbl.setStyleSheet(f"color: {RENK['vurgu']};")

        self.k_moral_lbl = QLabel("Moral: 70")
        self.b_moral_lbl = QLabel("B.Moral: 70")
        self.k_moral_lbl.setStyleSheet(f"color: {RENK['ikincil']};")
        self.b_moral_lbl.setStyleSheet(f"color: {RENK['ikincil']};")

        for w in [self.tur_lbl, self.brans_lbl, self.k_skor_lbl,
                  self.b_skor_lbl, self.k_moral_lbl, self.b_moral_lbl]:
            ust.addWidget(w)
            ust.addStretch()

        ana.addLayout(ust)

        # ── Ana içerik (3 kolon) ──
        icerik = QHBoxLayout()
        icerik.setSpacing(10)

        # Sol: Kullanıcı kartları
        sol_grup = QGroupBox("🃏 Senin Kartların")
        sol_layout = QVBoxLayout(sol_grup)

        self.kart_listesi = QListWidget()
        self.kart_listesi.setMinimumWidth(230)
        self.kart_listesi.itemClicked.connect(self._kart_secildi)
        self.kart_listesi.itemDoubleClicked.connect(self._kart_detay_goster)
        sol_layout.addWidget(QLabel("💡 Çift tık → Detay  |  🚫 Gri = Bu turda oynanamaz"))
        sol_layout.addWidget(self.kart_listesi)

        self.oyna_btn = QPushButton("▶️  Seçili Kartı Oyna")
        self.oyna_btn.setObjectName("btnYesil")
        self.oyna_btn.setEnabled(False)
        self.oyna_btn.clicked.connect(self._tur_oyna)
        sol_layout.addWidget(self.oyna_btn)

        icerik.addWidget(sol_grup)

        # Orta: Tur sonucu ekranı
        orta_grup = QGroupBox("⚔️  Tur Alanı")
        orta_layout = QVBoxLayout(orta_grup)
        orta_grup.setMinimumWidth(340)

        self.sonuc_metin = QTextEdit()
        self.sonuc_metin.setReadOnly(True)
        self.sonuc_metin.setFont(QFont("Consolas", 11))
        self.sonuc_metin.setStyleSheet(f"""
            QTextEdit {{
                background-color: {RENK['arka']};
                border: 1px solid {RENK['kart']};
                border-radius: 6px;
                padding: 8px;
                color: {RENK['metin']};
            }}
        """)
        orta_layout.addWidget(self.sonuc_metin)

        self.istatistik_tablo = QTableWidget(0, 5)
        self.istatistik_tablo.setHorizontalHeaderLabels(
            ["Tur", "Branş", "Sen", "Bilgisayar", "Sonuç"]
        )
        self.istatistik_tablo.horizontalHeader().setStretchLastSection(True)
        self.istatistik_tablo.setMaximumHeight(180)
        orta_layout.addWidget(QLabel("📊 Tur Geçmişi:"))
        orta_layout.addWidget(self.istatistik_tablo)

        icerik.addWidget(orta_grup)

        # Sağ: Bilgisayar kartları
        sag_grup = QGroupBox("🤖 Bilgisayar Kartları")
        sag_layout = QVBoxLayout(sag_grup)

        self.goster_gizle_btn = QPushButton("👁  Kartları Göster")
        self.goster_gizle_btn.setObjectName("btnMavi")
        self.goster_gizle_btn.clicked.connect(self._bilgisayar_kartlari_toggle)
        sag_layout.addWidget(self.goster_gizle_btn)

        self.b_kart_listesi = QListWidget()
        self.b_kart_listesi.setMinimumWidth(230)
        self.b_kart_listesi.itemDoubleClicked.connect(self._b_kart_detay_goster)
        sag_layout.addWidget(self.b_kart_listesi)

        icerik.addWidget(sag_grup)

        ana.addLayout(icerik)

        # Alt: Durum mesajı
        self.durum_lbl = QLabel("Kartını seç ve 'Oyna' butonuna tıkla!")
        self.durum_lbl.setAlignment(Qt.AlignCenter)
        self.durum_lbl.setFont(QFont("Segoe UI", 12))
        self.durum_lbl.setStyleSheet(f"color: {RENK['sari']}; padding: 6px;")
        ana.addWidget(self.durum_lbl)

    def _arayuzu_guncelle(self):
        brans = self.yonetici.siradaki_brans()
        emoji = BRANS_EMOJI.get(brans, "🏅")
        renk = BRANS_RENK.get(brans, "#fff")
        tur = self.yonetici._tur_no + 1

        self.tur_lbl.setText(f"Tur: {tur}")
        self.brans_lbl.setText(f"Branş: {emoji} {brans}")
        self.brans_lbl.setStyleSheet(f"color: {renk};")
        self.k_skor_lbl.setText(f"Sen: {self.yonetici.kullanici.skor}")
        self.b_skor_lbl.setText(f"Bilgisayar: {self.yonetici.bilgisayar.skor}")
        self.k_moral_lbl.setText(f"🧠 Moral: {self.yonetici.kullanici.moral}")
        self.b_moral_lbl.setText(f"🤖 Moral: {self.yonetici.bilgisayar.moral}")

        self.kart_listesi.clear()
        self._secili_kart = None
        self.oyna_btn.setEnabled(False)

        brans_kartlari = self.yonetici.kullanici.brans_kartlari(brans)

        # ── YENİ: aktif_brans parametresiyle kartlar listeleniyor ──
        # Doğru branştan olan kartlar önce, sonra diğerleri (ikisi de görünür ama
        # yanlış branş olanlar devre dışı + [FARKLI LİG] etiketli)
        dogru_brans = [k for k in self.yonetici.kullanici.kart_listesi if k.brans == brans]
        yanlis_brans = [k for k in self.yonetici.kullanici.kart_listesi if k.brans != brans]

        for kart in dogru_brans:
            item = kart_item_olustur(kart.kart_bilgisi(), aktif_brans=brans)
            self.kart_listesi.addItem(item)

        if yanlis_brans:
            # Ayraç satırı
            ayirac = QListWidgetItem(f"── Diğer Ligler (Bu turda seçilemez) ──")
            ayirac.setForeground(QColor("#555"))
            ayirac.setFlags(Qt.NoItemFlags)
            self.kart_listesi.addItem(ayirac)

            for kart in yanlis_brans:
                item = kart_item_olustur(kart.kart_bilgisi(), aktif_brans=brans)
                self.kart_listesi.addItem(item)

        if not brans_kartlari:
            self.durum_lbl.setText(f"❌ Bu turda {brans} kartın yok! 'Oyna' ile hükmen kaybedebilirsin.")
            self.oyna_btn.setEnabled(True)
            self.oyna_btn.setText("⚠️  Hükmen Kaybet (Devam Et)")
        else:
            self.durum_lbl.setText(f"Branş: {emoji} {brans}  |  Sadece {emoji} kartlarını seçebilirsin!")
            self.oyna_btn.setText("▶️  Seçili Kartı Oyna")

        self._bilgisayar_listesini_guncelle()

    def _bilgisayar_listesini_guncelle(self):
        self.b_kart_listesi.clear()
        if self._bilgisayar_kartlari_gorunsun:
            for kart in self.yonetici.bilgisayar.kart_listesi:
                item = kart_item_olustur(kart.kart_bilgisi())
                self.b_kart_listesi.addItem(item)
        else:
            for kart in self.yonetici.bilgisayar.kart_listesi:
                item = QListWidgetItem("🔒  Gizli Kart")
                item.setForeground(QColor(RENK['ikincil']))
                self.b_kart_listesi.addItem(item)

    def _bilgisayar_kartlari_toggle(self):
        self._bilgisayar_kartlari_gorunsun = not self._bilgisayar_kartlari_gorunsun
        self.goster_gizle_btn.setText(
            "🙈  Kartları Gizle" if self._bilgisayar_kartlari_gorunsun else "👁  Kartları Göster"
        )
        self._bilgisayar_listesini_guncelle()

    def _kart_secildi(self, item: QListWidgetItem):
        data = item.data(Qt.UserRole)
        if not data:
            return

        # ── YENİ: Branş kontrolü – yanlış ligden kart seçilemez ──
        aktif_brans = self.yonetici.siradaki_brans()
        if data.get("brans") != aktif_brans:
            self.durum_lbl.setText(
                f"🚫 Bu kart {data['brans']} ligine ait! "
                f"Şu an {BRANS_EMOJI.get(aktif_brans,'')} {aktif_brans} oynuyorsun."
            )
            self.durum_lbl.setStyleSheet(f"color: {RENK['vurgu']}; padding: 6px;")
            self.kart_listesi.clearSelection()
            self._secili_kart = None
            self.oyna_btn.setEnabled(False)
            return

        if data.get("oynanabilir"):
            self._secili_kart = data
            self.oyna_btn.setEnabled(True)
            self.durum_lbl.setText(f"✅ Seçili: {data['ad']}  |  Oyna butonuna bas!")
            self.durum_lbl.setStyleSheet(f"color: {RENK['yesil']}; padding: 6px;")

    def _kart_detay_goster(self, item: QListWidgetItem):
        data = item.data(Qt.UserRole)
        if data:
            dialog = KartDetayDialog(data, self)
            dialog.exec_()

    def _b_kart_detay_goster(self, item: QListWidgetItem):
        if not self._bilgisayar_kartlari_gorunsun:
            return
        data = item.data(Qt.UserRole)
        if data:
            dialog = KartDetayDialog(data, self)
            dialog.exec_()

    def _tur_oyna(self):
        brans = self.yonetici.siradaki_brans()
        brans_kartlari = self.yonetici.kullanici.brans_kartlari(brans)

        if not brans_kartlari:
            secili_kart_obj = None
        elif self._secili_kart is None:
            self.durum_lbl.setText("⚠️  Önce bir kart seç!")
            return
        else:
            # ── YENİ: _tur_oyna içinde de branş güvenlik kontrolü ──
            if self._secili_kart.get("brans") != brans:
                self.durum_lbl.setText(
                    f"🚫 Seçili kart bu lige ait değil! "
                    f"{BRANS_EMOJI.get(brans,'')} {brans} kartı seç."
                )
                return

            secili_kart_obj = self._kart_obj_map.get(self._secili_kart['ad'])
            if secili_kart_obj is None or not secili_kart_obj.oynanabilir:
                self.durum_lbl.setText("⚠️  Bu kart oynanamaz!")
                return

        sonuc = self.yonetici.tur_oyna(secili_kart_obj, self.zorluk)

        if "hata" in sonuc:
            self.durum_lbl.setText(f"❌ {sonuc['hata']}")
            return

        self._sonucu_goster(sonuc)
        self._istatistik_guncelle(sonuc)

        if sonuc.get("oyun_bitti"):
            QTimer.singleShot(800, self._oyun_bitti_ekrani)
        else:
            QTimer.singleShot(300, self._arayuzu_guncelle)

    def _sonucu_goster(self, sonuc: dict):
        if sonuc.get("sonuc") == "atlandi":
            self.sonuc_metin.append(
                f"\n── Tur {sonuc['tur']} ──\n"
                f"⏭  {sonuc['brans']} branşında her iki tarafta da kart yok. Tur atlandı.\n"
            )
            return
        if "hukmen" in sonuc.get("sonuc", ""):
            kazanan = "Bilgisayar" if "bilgisayar" in sonuc["sonuc"] else "Sen"
            self.sonuc_metin.append(
                f"\n── Tur {sonuc['tur']} ──\n"
                f"⚠️  Hükmen galibiyet: {kazanan} (+8 puan)\n"
            )
            return

        k_kart = sonuc["kullanici_kart"]
        b_kart = sonuc["bilgisayar_kart"]
        s = sonuc["sonuc"]
        emoji_sonuc = "🏆 KAZANDIN!" if s == "kazandi" else ("🤝 BERABERE" if s == "berabere" else "💀 KAYBETTİN")
        renk_sonuc = RENK["yesil"] if s == "kazandi" else (RENK["sari"] if s == "berabere" else RENK["vurgu"])

        metin = (
            f"\n{'='*42}\n"
            f"⚡ TUR {sonuc['tur']}  |  {BRANS_EMOJI.get(sonuc['brans'],'')} {sonuc['brans']}\n"
            f"🎯 Özellik: {sonuc['secili_ozellik']}\n"
            f"{'─'*42}\n"
            f"Sen       : {k_kart['ad']} ({k_kart['takim']})\n"
            f"  Puan    : {sonuc['kullanici_perf']}\n"
            f"  +       : {sonuc['kullanici_kazanilan_puan']} puan\n"
            f"{'─'*42}\n"
            f"Bilgisayar: {b_kart['ad']} ({b_kart['takim']})\n"
            f"  Puan    : {sonuc['bilgisayar_perf']}\n"
            f"  +       : {sonuc['bilgisayar_kazanilan_puan']} puan\n"
            f"{'─'*42}\n"
            f"  {emoji_sonuc}\n"
            f"Skor: Sen {sonuc['kullanici_skor']}  –  Bilgisayar {sonuc['bilgisayar_skor']}\n"
            f"{'='*42}\n"
        )
        self.sonuc_metin.append(metin)
        self.sonuc_metin.verticalScrollBar().setValue(
            self.sonuc_metin.verticalScrollBar().maximum()
        )
        self.durum_lbl.setText(f"{emoji_sonuc}  |  Sen: {sonuc['kullanici_skor']}  –  B: {sonuc['bilgisayar_skor']}")
        self.durum_lbl.setStyleSheet(f"color: {renk_sonuc}; padding: 6px;")

    def _istatistik_guncelle(self, sonuc: dict):
        if "hukmen" in sonuc.get("sonuc", "") or sonuc.get("sonuc") == "atlandi":
            return
        satir = self.istatistik_tablo.rowCount()
        self.istatistik_tablo.insertRow(satir)
        s = sonuc["sonuc"]
        sonuc_metin = "✅ Kazandın" if s == "kazandi" else ("🤝 Berabere" if s == "berabere" else "❌ Kaybettin")
        degerler = [
            str(sonuc["tur"]),
            BRANS_EMOJI.get(sonuc["brans"], "") + " " + sonuc["brans"],
            f"{sonuc['kullanici_kart']['ad']} ({sonuc['kullanici_perf']})",
            f"{sonuc['bilgisayar_kart']['ad']} ({sonuc['bilgisayar_perf']})",
            sonuc_metin,
        ]
        for j, d in enumerate(degerler):
            self.istatistik_tablo.setItem(satir, j, QTableWidgetItem(d))
        self.istatistik_tablo.scrollToBottom()

    def _oyun_bitti_ekrani(self):
        ozet = self.yonetici.kazanani_belirle()
        parent = self.parent()
        if parent:
            parent.oyun_bitti_goster(ozet, self.yonetici.istatistik.rapor())

# OYUN SONU EKRANI

class OyunSonuEkrani(QWidget):
    def __init__(self, ozet: dict, rapor: list, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(16)

        kazanan = ozet.get("kazanan", "?")
        if kazanan == "Kullanici":
            emoji = "🏆"
            baslik_metin = "TEBRİKLER, KAZANDIN!"
            renk = RENK["yesil"]
        elif kazanan == "Bilgisayar":
            emoji = "💻"
            baslik_metin = "BİLGİSAYAR KAZANDI!"
            renk = RENK["vurgu"]
        else:
            emoji = "🤝"
            baslik_metin = "BERABERE!"
            renk = RENK["sari"]

        baslik = QLabel(f"{emoji}  {baslik_metin}")
        baslik.setFont(QFont("Segoe UI", 22, QFont.Bold))
        baslik.setAlignment(Qt.AlignCenter)
        baslik.setStyleSheet(f"color: {renk};")
        layout.addWidget(baslik)

        skor_grup = QGroupBox("📊 Final Skoru")
        skor_layout = QGridLayout(skor_grup)
        bilgiler = [
            ("👤 Sen (Puan)", str(ozet["kullanici_skor"])),
            ("🤖 Bilgisayar (Puan)", str(ozet["bilgisayar_skor"])),
            ("✅ Sen Galibiyetleri", str(ozet["kullanici_galibiyet"])),
            ("✅ B. Galibiyetleri", str(ozet["bilgisayar_galibiyet"])),
            ("🤝 Sen Beraberlikler", str(ozet["kullanici_beraberlik"])),
            ("🤝 B. Beraberlikler", str(ozet["bilgisayar_beraberlik"])),
            ("🔢 Toplam Tur", str(ozet["toplam_tur"])),
        ]
        for i, (etiket, deger) in enumerate(bilgiler):
            lbl = QLabel(etiket + ":")
            val = QLabel(deger)
            val.setFont(QFont("Segoe UI", 13, QFont.Bold))
            val.setStyleSheet(f"color: {RENK['sari']};")
            skor_layout.addWidget(lbl, i, 0)
            skor_layout.addWidget(val, i, 1)
        layout.addWidget(skor_grup)

        rapor_grup = QGroupBox("📋 Tur Raporu")
        rapor_layout = QVBoxLayout(rapor_grup)
        tablo = QTableWidget(len(rapor), 7)
        tablo.setHorizontalHeaderLabels(
            ["Tur", "Branş", "Özellik", "Sen", "S.Puan", "Bilgisayar", "B.Puan"]
        )
        for i, tur in enumerate(rapor):
            degerler = [
                str(tur["tur"]),
                tur["brans"],
                tur["ozellik"],
                tur["k_kart"],
                str(tur["k_puan"]),
                tur["b_kart"],
                str(tur["b_puan"]),
            ]
            for j, d in enumerate(degerler):
                tablo.setItem(i, j, QTableWidgetItem(d))
        tablo.horizontalHeader().setStretchLastSection(True)
        rapor_layout.addWidget(tablo)
        layout.addWidget(rapor_grup)

        tekrar_btn = QPushButton("🔄  Yeniden Oyna")
        tekrar_btn.setObjectName("btnYesil")
        tekrar_btn.setFixedWidth(200)
        tekrar_btn.clicked.connect(lambda: parent.yeniden_baslat() if parent else None)
        btn_c = QHBoxLayout()
        btn_c.addStretch()
        btn_c.addWidget(tekrar_btn)
        btn_c.addStretch()
        layout.addLayout(btn_c)

# ANA PENCERE

class AnaEkran(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🏆 Akıllı Sporcu Kart Ligi")
        self.setMinimumSize(1100, 750)
        self.setStyleSheet(STILSAYFASI)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.baslangic = BaslangicEkrani()
        self.baslangic.baslat_btn.clicked.connect(self._oyunu_baslat)
        self.stack.addWidget(self.baslangic)

    def _oyunu_baslat(self):
        zorluk = self.baslangic.zorluk_combo.currentText()
        try:
            dosya = os.path.join(os.path.dirname(__file__), "sporcular.csv")
            self.yonetici = OyunYonetici(dosya)
        except FileNotFoundError as e:
            QMessageBox.critical(self, "Hata", str(e))
            return

        self.oyun_ekrani = OyunEkrani(self.yonetici, zorluk, parent=self)
        self.stack.addWidget(self.oyun_ekrani)
        self.stack.setCurrentWidget(self.oyun_ekrani)

    def oyun_bitti_goster(self, ozet: dict, rapor: list):
        sonu_ekrani = OyunSonuEkrani(ozet, rapor, parent=self)
        self.stack.addWidget(sonu_ekrani)
        self.stack.setCurrentWidget(sonu_ekrani)

    def yeniden_baslat(self):
        while self.stack.count() > 1:
            w = self.stack.widget(1)
            self.stack.removeWidget(w)
            w.deleteLater()
        self.stack.setCurrentWidget(self.baslangic)

# GİRİŞ NOKTASI

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    pencere = AnaEkran()
    pencere.show()
    sys.exit(app.exec_())
