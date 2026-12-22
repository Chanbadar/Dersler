import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_report():
    doc = docx.Document()

    # Sayfa Kenar Boşlukları (Standart 1 inç / 2.54 cm)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)

    # Renk Paleti (Kurumsal & Akademik)
    COLOR_PRIMARY = RGBColor(27, 54, 93)      # Lacivert / Deep Navy
    COLOR_SECONDARY = RGBColor(46, 91, 136)   # Slate Blue
    COLOR_ACCENT = RGBColor(49, 130, 206)     # Cerulean Blue
    COLOR_TEXT = RGBColor(45, 55, 72)         # Koyu Gri Metin
    COLOR_MUTED = RGBColor(113, 128, 150)     # Açıklama / İkincil
    COLOR_CODE_BG = "F7FAFC"
    COLOR_BORDER = "CBD5E0"
    COLOR_TABLE_HEADER = "1B365D"
    COLOR_ROW_ALT = "F7FAFC"

    def set_cell_shading(cell, color_hex):
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
        cell._tc.get_or_add_tcPr().append(shd)

    def set_cell_borders(cell, top="none", bottom="none", left="none", right="none", color="CBD5E0", sz="4"):
        tcPr = cell._tc.get_or_add_tcPr()
        borders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'<w:top w:val="{top}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:left w:val="{left}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:bottom w:val="{bottom}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:right w:val="{right}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'</w:tcBorders>'
        )
        tcPr.append(borders)

    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            f'<w:top w:w="{top}" w:type="dxa"/>'
            f'<w:left w:w="{left}" w:type="dxa"/>'
            f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
            f'<w:right w:w="{right}" w:type="dxa"/>'
            f'</w:tcMar>'
        )
        tcPr.append(tcMar)

    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(22)
        run.font.bold = True
        run.font.color.rgb = COLOR_PRIMARY
        return p

    def add_subtitle(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(16)
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = COLOR_SECONDARY
        return p

    def add_meta_info(data):
        table = doc.add_table(rows=len(data), cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        widths = [Inches(2.5), Inches(4.0)]
        for i, (k, v) in enumerate(data):
            row = table.rows[i]
            cell_k = row.cells[0]
            cell_v = row.cells[1]
            cell_k.width = widths[0]
            cell_v.width = widths[1]

            set_cell_shading(cell_k, "EDF2F7")
            set_cell_shading(cell_v, "FFFFFF")
            set_cell_borders(cell_k, bottom="single", color=COLOR_BORDER)
            set_cell_borders(cell_v, bottom="single", color=COLOR_BORDER)
            set_cell_margins(cell_k, top=70, bottom=70, left=120, right=120)
            set_cell_margins(cell_v, top=70, bottom=70, left=120, right=120)

            pk = cell_k.paragraphs[0]
            pk.paragraph_format.space_before = Pt(0)
            pk.paragraph_format.space_after = Pt(0)
            rk = pk.add_run(k)
            rk.font.name = "Calibri"
            rk.font.size = Pt(10)
            rk.font.bold = True
            rk.font.color.rgb = COLOR_PRIMARY

            pv = cell_v.paragraphs[0]
            pv.paragraph_format.space_before = Pt(0)
            pv.paragraph_format.space_after = Pt(0)
            rv = pv.add_run(v)
            rv.font.name = "Calibri"
            rv.font.size = Pt(10)
            rv.font.color.rgb = COLOR_TEXT

        p_after = doc.add_paragraph()
        p_after.paragraph_format.space_before = Pt(0)
        p_after.paragraph_format.space_after = Pt(16)

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = COLOR_PRIMARY
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = COLOR_SECONDARY
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = COLOR_ACCENT
        return p

    def add_p(text, space_after=6, bold=False, italic=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(10.5)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = COLOR_TEXT
        return p

    def add_bullet(text):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(10.5)
        run.font.color.rgb = COLOR_TEXT
        return p

    def add_callout(text, title="Kritik Mimari Not"):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        cell = table.cell(0, 0)
        cell.width = Inches(6.5)
        set_cell_shading(cell, "EBF8FF")
        set_cell_borders(cell, left="single", color="3182CE", sz="24")
        set_cell_margins(cell, top=120, bottom=120, left=180, right=140)

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        r_title = p.add_run(f"📌 {title}: ")
        r_title.font.name = "Calibri"
        r_title.font.size = Pt(10)
        r_title.font.bold = True
        r_title.font.color.rgb = COLOR_PRIMARY

        r_text = p.add_run(text)
        r_text.font.name = "Calibri"
        r_text.font.size = Pt(9.5)
        r_text.font.color.rgb = COLOR_TEXT

        p_after = doc.add_paragraph()
        p_after.paragraph_format.space_before = Pt(0)
        p_after.paragraph_format.space_after = Pt(6)

    def add_image_evidence(img_path, caption):
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(8)
            p_img.paragraph_format.space_after = Pt(3)
            p_img.paragraph_format.keep_with_next = True
            run = p_img.add_run()
            run.add_picture(img_path, width=Inches(6.2))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(0)
            p_cap.paragraph_format.space_after = Pt(10)
            run_cap = p_cap.add_run(f"Şekil: {caption}")
            run_cap.font.name = "Calibri"
            run_cap.font.size = Pt(9)
            run_cap.font.italic = True
            run_cap.font.color.rgb = COLOR_MUTED
        else:
            add_p(f"[HATA: Görsel bulunamadı -> {img_path}]", space_after=6)

    # ------------------- BAŞLIK VE KİMLİK -------------------
    add_title("BULUT BİLİŞİM DERSİ UYGULAMA RAPORU")
    add_subtitle("Hafta 7: Etkinlik Kaydı ve Eşzamansız Bildirim Mimarisi")

    meta_data = [
        ("Öğrenci Adı Soyadı:", "Arda Kumartaşlıoğlu"),
        ("Öğrenci Numarası:", "16008122022"),
        ("Ders Adı:", "Bulut Bilişim (Bilgisayar Mühendisliği Lisans Programı)"),
        ("Uygulama Konusu:", "Mikroservisler Arası Asenkron İletişim, Outbox Deseni, RabbitMQ ve İdempotentlik"),
        ("Çalışma Ortamı:", "Linux Sanal Makine (192.168.122.88 / Arch Linux / Docker Compose)"),
        ("Teslim Tarihi:", "Kasım 2026")
    ]
    add_meta_info(meta_data)

    # ==================== BÖLÜM 1 ====================
    add_h1("1. BİLEŞENLER VE MİMARİ YAPI")
    add_p(
        "Hafta 7 yerel uygulama çalışmasında; modern bulut bilişim ve dağıtık mikroservis mimarilerinde sıkça başvurulan "
        "eşzamansız (asenkron) mesajlaşma, Transactional Outbox deseni, mesaj kuyruklarında yük dengeleme/tamponlama, "
        "arıza anında veri kaybını önleme ve idempotent tüketici mekanizmaları incelenmiştir. Sistem, Docker Compose "
        "orkestrasyonu altında birbirinden bağımsız olarak çalışan üç temel servis ve izole veri depolarından oluşmaktadır:"
    )

    add_bullet("Kayıt Servisi (kayit - Port 8080): İstemcilerden gelen etkinlik kayıt isteklerini REST API (POST /kayitlar) üzerinden karşılar. Kontenjan kontrolü, mükerrer kayıt denetimi ve iş kurallarını işletir. SQLite veri deposu (kayit-verisi) üzerinde katılımcı kaydı ile bildirim outbox satırını tek bir atomik veritabanı işlemi (BEGIN IMMEDIATE) içinde saklar. Bünyesindeki arka plan aktarım görevi (relay), bekleyen outbox işlerini RabbitMQ mesaj aracısına iletir ve yayıncı onayı (publisher confirms) aldıktan sonra durumu günceller.")
    add_bullet("Mesaj Aracısı (mesaj-aracisi / RabbitMQ 4.1 - Port 15672): AMQP 0-9-1 protokolü üzerinden çalışan kurumsal mesaj aracısıdır. hafta7.bildirim adlı kalıcı (durable) iş kuyruğunu ve işlenemeyen hatalı iletiler için hafta7.basarisiz (Dead Letter Queue - DLQ) kuyruğunu yönetir. Mesajları kalıcı disk hacminde (mesaj-verisi) tamponlayarak kayıt ve bildirim servisleri arasındaki zamansal ve konumsal bağımlılığı (temporal decoupling) tamamen ortadan kaldırır.")
    add_bullet("Bildirim Servisi (bildirim - Port 8081): Mesaj aracısının hafta7.bildirim kuyruğunu asenkron olarak dinleyen tüketicidir (worker). Gelen bildirim işlerini tüketir, idempotent mantıkla çalışan izole SQLite veri deposuna (bildirim-verisi) işler. Başarılı işleme sonrasında RabbitMQ'ya tüketici tamamlama onayı (manual ACK) verir. Tamamlanan veya yinelenen işlem sonuçlarını REST API (GET /sonuclar) üzerinden dış dünyaya sunar.")

    add_callout(
        "Sistemde veri sahipliği (data ownership) prensibi gereğince 'Database-per-Service' deseni eksiksiz uygulanmıştır. "
        "Kayıt servisi ve bildirim servisi asla birbirlerinin veritabanı dosyasına doğrudan erişmez. İki servis arasındaki "
        "yegane entegrasyon kanalı RabbitMQ mesaj aracısı üzerinden iletilen asenkron bildirim etkinlikleridir.",
        "Veri Sahipliği ve Servis Ayrımı"
    )

    add_h2("1.1 Sistem Başlatma ve Konteyner Sağlık Durumları")
    add_p(
        "Sanal makine üzerinde docker compose up --build -d komutu çalıştırılarak konteynerler derlenmiş ve "
        "kullanıma alınmıştır. Docker Compose başlangıç sırası kurallarına göre öncelikle mesaj aracısı (mesaj-aracisi) "
        "başlatılmış; RabbitMQ sağlık kontrolünden (rabbitmq-diagnostics check_running) 'healthy' onayı aldıktan sonra "
        "kayıt ve bildirim servisleri ayağa kaldırılmıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/01_docker_compose_ps.png",
        "Docker Compose konteynerlerinin aktif ve healthy durumları"
    )
    add_p(
        "Yukarıdaki terminal çıktısında görüldüğü üzere; hafta7-mesaj-aracisi-1, hafta7-kayit-1 ve hafta7-bildirim-1 servislerinin "
        "üçü de Up (healthy) statüsündedir. Konteyner portları host makine üzerinde 127.0.0.1 arabirimiyle eşlenmiştir."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/02_initial_logs.png",
        "Kayıt ve Bildirim servislerinin başlangıç logları ve RabbitMQ bağlantı onayı"
    )
    add_p(
        "Servis başlangıç logları incelendiğinde; kayıt servisinin mesaj aracısına başarıyla bağlandığı, bildirim servisinin ise "
        "hafta7.bildirim kuyruğunu dinlemek üzere tüketici oturumunu (pika consumer) hazır hale getirdiği teyit edilmiştir."
    )

    # ==================== BÖLÜM 2 ====================
    add_h1("2. REST ETKİNLİK KAYIT DENEYLERİ VE İŞ KURALLARI SINAMASI")
    add_p(
        "Kayıt servisi üzerindeki başlangıç durumu incelenmiş; geçerli ve hatalı REST istekleri gönderilerek "
        "iş kuralları (business rules), doğrulama filtreleri ve hata yönetimi mekanizmaları sınanmıştır."
    )

    add_h2("2.1 Başlangıç Etkinlik Verisinin İncelenmesi")
    add_p(
        "Kayıt servisinin GET /etkinlikler uç noktası sorgulanarak sistemde tanımlı başlangıç etkinlikleri listelenmiştir."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/03_etkinlikler_listesi.png",
        "Sistem başlangıcında tanımlı etkinliklerin listesi (GET /etkinlikler)"
    )
    add_p(
        "Çıktıda Etkinlik 42 (Bulut Bilişim Atölyesi, 5 kontenjan, kayıt açık), Etkinlik 43 (Mikroservis Semineri, 2 kontenjan, "
        "kayıt açık) ve Etkinlik 44 (Kayıtları Kapanmış Etkinlik, kayıt kapalı) durumları açıkça gözlemlenmektedir."
    )

    add_h2("2.2 Geçerli İlk Kaydın Oluşturulması ve Asenkron Tüketim")
    add_p(
        "Etkinlik 42 için katilimciId=108 değeriyle POST /kayitlar uç noktasına ilk geçerli kayıt isteği iletilmiştir. "
        "Servis 201 Created durum kodu ile kaydı onaylamış ve benzersiz bir bildirim iş kimliği (is-b914e2f9981740a7802dd667d169591d) "
        "üreterek outbox tablosuna yazmıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/04_ilk_kayit_olusturma.png",
        "Geçerli kayıt isteği sonucunda 201 Created yanıtı ve oluşturulan bildirimIsId"
    )
    add_p(
        "Oluşturulan kayıt ardından eşzamanlı olarak hem Kayıt API'sinden (GET /kayitlar/1) hem de Bildirim API'sinden "
        "(GET /sonuclar) sorgulanmıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/05_kayit_ve_bildirim_sorgulama.png",
        "Kayıt durumu (onaylandi) ve Bildirim sonucu (tamamlandi, teslimSayisi=1)"
    )
    add_p(
        "Görüldüğü üzere kayıt servisinde durum 'onaylandi' ve aktarimDurumu 'araciya_iletildi' olarak güncellenirken, "
        "bildirim servisinde aynı iş kimliğiyle 'tamamlandi' durumlu sonuç kaydı oluşturulmuş ve teslimSayisi 1 olarak set edilmiştir."
    )

    add_h2("2.3 Hatalı İsteklerin ve Doğrulama Kurallarının Sınanması")
    add_p(
        "Sistemin dayanıklılığını ve veri bütünlüğünü doğrulamak amacıyla üç farklı uç senaryo test edilmiştir:"
    )

    add_h3("A. Çift Kayıt İstemi (Duplicate Registration)")
    add_p(
        "Aynı etkinlik (42) ve aynı katılımcı (108) ile ikinci kez kayıt isteği gönderildiğinde kayıt servisi "
        "409 Conflict durum kodu ve MEVCUT_KAYIT hata kodu ile isteği reddetmiştir. Veritabanındaki UNIQUE kısıtı "
        "ve iş kuralı sayesinde mükerrer kayıt oluşumu ve mükerrer bildirim tetiklenmesi engellenmiştir."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/06_hata_mevcut_kayit.png",
        "Mükerrer kayıt denemesinde dönen 409 Conflict ve MEVCUT_KAYIT hatası"
    )

    add_h3("B. Eksik Alan Gönderimi (Validation Error)")
    add_p(
        "Zorunlu olan katilimciId alanı içermeyen eksik bir JSON gövdesi ('{\"etkinlikId\":42}') gönderildiğinde, "
        "servis 400 Bad Request ve GECERSIZ_ALAN yanıtı döndürerek doğrulama katmanının başarıyla çalıştığını kanıtlamıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/07_hata_eksik_alan.png",
        "Eksik gövde gönderiminde dönen 400 Bad Request ve GECERSIZ_ALAN hatası"
    )

    add_h3("C. Bulunamayan Etkinlik ve Kayıtları Kapalı Etkinlik")
    add_p(
        "Sistemde bulunmayan etkinlik kimliği (etkinlikId=999) ile istek yapıldığında 404 Not Found ve ETKINLIK_YOK yanıtı alınmıştır. "
        "Kayıtları kapalı olan etkinlik (etkinlikId=44) seçildiğinde ise sistem 409 Conflict ve KAYIT_KAPALI hata kodunu üretmiştir."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/08_hata_etkinlik_yok_ve_kapali.png",
        "Bulunamayan etkinlik (404) ve kapalı etkinlik (409) hata yanıtları"
    )

    # ==================== BÖLÜM 3 ====================
    add_h1("3. BİLDİRİM HİZMETİNİ DURDURMA VE KUYRUK DENEYİ (TEMPORAL DECOUPLING)")
    add_p(
        "Mikroservis mimarilerinin en kritik avantajlarından biri zamansal ayrıklıktır (temporal decoupling). "
        "Tüketici servisin (bildirim) geçici olarak devre dışı kalması, bağımsız çalışan üretici servisin (kayit) "
        "istemcilere hizmet vermesini engellememelidir."
    )

    add_h2("3.1 Bildirim Tüketicisinin Kapatılması")
    add_p(
        "docker compose stop bildirim komutu ile bildirim servisi kapatılmış; kayıt servisi ve mesaj aracısının "
        "çalışmaya devam ettiği doğrulanmıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/09_bildirim_durdurma.png",
        "Bildirim servisi durdurulmuş, mesaj-aracisi ve kayit aktif durumdadır"
    )

    add_h2("3.2 Tüketici Kapalıyken Yeni Kayıt Oluşturma ve Outbox Durumu")
    add_p(
        "Bildirim servisi kapalı durumdayken katilimciId=109 ile Etkinlik 42'ye yeni bir kayıt isteği gönderilmiştir. "
        "Kayıt servisi isteği başarıyla kabul etmiş ve 201 Created yanıtı üretmiştir. Ardından GET /outbox uç noktası "
        "sorgulanarak oluşturulan iletinin outbox durumu incelenmiştir."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/10_tuketici_kapaliyken_kayit_ve_outbox.png",
        "Tüketici kapalıyken 201 Created ile kayıt başarıyla tamamlandı ve mesaj aracıya aktarıldı"
    )
    add_p(
        "Çıktıda görüldüğü üzere; tüketici tamamen ölü olmasına rağmen kayıt işlemi başarıyla gerçekleşmiştir. "
        "Kayıt servisinin relay görevi mesajı RabbitMQ'ya ulaştırmış ve 'araciya_iletildi' olarak işaretlemiştir. "
        "Bu durum, istemcinin tüketici gecikmelerinden veya arızalarından izole edildiğini kanıtlamaktadır."
    )

    add_h2("3.3 RabbitMQ Kuyruğunda Bekleyen Mesajların Doğrulanması")
    add_p(
        "RabbitMQ kontrol komutları (rabbitmqctl list_queues) çalıştırılarak hafta7.bildirim kuyruğunun durumu sorgulanmıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/11_rabbitmq_kuyruk_ready.png",
        "hafta7.bildirim kuyruğunda 1 adet ready mesajın bekletildiği görülmektedir"
    )
    add_p(
        "Sonuç tablosunda messages_ready değerinin 1 olduğu açıkça görülmektedir. Tüketici hatta olmadığı için mesaj kuyrukta "
        "güvenle tamponlanmış, hiçbir veri kaybı yaşanmamıştır."
    )

    add_h2("3.4 Tüketicinin Yeniden Başlatılması ve Bekleyen İşin Tamamlanması")
    add_p(
        "docker compose start bildirim komutu ile tüketici servisi yeniden devreye alınmıştır. Bildirim logları ve "
        "GET /sonuclar uç noktası incelenmiştir."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/12_tuketici_yeniden_baslatma_ve_tuketim.png",
        "Bildirim servisi başlar başlamaz kuyruktaki mesajı tüketmiş ve sonuclar tablosuna kaydetmiştir"
    )
    add_p(
        "Loglarda 'SONUC_OLUSTURULDU' ifadesi izlenmiş; GET /sonuclar çıktısında katilimci 109'a ait bildirim sonucunun "
        "başarıyla kaydedildiği ve kuyruktaki bekleyen işin sıfırlandığı doğrulanmıştır."
    )

    # ==================== BÖLÜM 4 ====================
    add_h1("4. AYNI BİLDİRİM İŞİNİ TEKRAR GÖNDERME VE İDEMPOTENTLİK")
    add_p(
        "Dağıtık sistemlerde 'en az bir kez teslim' (at-least-once delivery) garantisi sunan mesaj aracılarında, "
        "şebeke kesintileri veya onay (ACK) kaybı nedeniyle aynı iletinin tüketiciye birden fazla kez ulaşması olağan bir durumdur. "
        "Tüketicinin sistemi tutarsızlığa sürüklememesi için 'idempotent' tasarlanması zorunludur."
    )
    add_p(
        "Kayıt 1 için POST /kayitlar/1/bildirimi-tekrarla uç noktası çağrılarak aynı bildirimİsId değerine sahip mesaj "
        "kasıtlı olarak kuyruğa ikinci kez pompalanmıştır. İşlem öncesi ve sonrası bildirim sonuçları karşılaştırılmıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/13_idempotent_tekrar_isleme.png",
        "Mükerrer mesaj işlendiğinde yeni satır eklenmediği, teslimSayisi değerinin 2'ye çıktığı ve TEKRAR_TANINDI logu"
    )
    add_p(
        "Elde edilen kanıtlar incelendiğinde:\n"
        "1. Bildirim sonuç deposunda aynı isId için ikinci bir sonuç satırı açılmamış, tek satır bütünlüğü korunmuştur.\n"
        "2. İlk tamamlanma zamanı (tamamlanmaZamani) değişmeden kalmış, ancak teslimSayisi değeri 1'den 2'ye yükselmiştir.\n"
        "3. Bildirim servisi konsol logunda 'TEKRAR_TANINDI: is-... daha once islenmis' kaydı düşülmüş ve mesaj başarıyla ACK edilmiştir.\n"
        "Bu deney, tüketicinin idempotent yapısının mükerrer mesaj bombardımanında dahi veri tutarlılığını koruduğunu ispatlamaktadır."
    )

    # ==================== BÖLÜM 5 ====================
    add_h1("5. VERİ KALICILIĞI (PERSISTENCE) VE KOD DEĞİŞİKLİĞİ DENEYİ")
    add_p(
        "Bu aşamada konteyner yaşam döngüsü ile veri yaşam döngüsünün ayrımı incelenmiş; ardından iş kuralı "
        "değişikliği yapılarak derleme ve canlı test adımları yürütülmüştür."
    )

    add_h2("5.1 Hacimleri Koruyarak Konteynerleri Yeniden Oluşturma")
    add_p(
        "docker compose down komutu ile tüm çalışan servis konteynerleri ve sanal ağ silinmiş, ancak kalıcı Docker "
        "hacimleri (named volumes: kayit-verisi, bildirim-verisi, mesaj-verisi) silinmemiştir. Ardından sistem "
        "docker compose up -d ile yeniden ayağa kaldırılmış ve önceki kayıtların varlığı sorgulanmıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/14_kalicilik_testi.png",
        "Konteynerler tamamen yeniden oluşturulmasına rağmen kayıt ve bildirim verilerinin korunduğu kanıtı"
    )
    add_p(
        "Konteynerlerin yeniden oluşturulmasına rağmen GET /kayitlar/1 ve GET /sonuclar sorguları eksiksiz yanıt vermiştir. "
        "Bu durum, Named Volume mimarisinin konteyner çökmesi veya güncellenmesi durumlarında veri kaybını önlediğini göstermektedir."
    )

    add_h2("5.2 Doğrulama Kuralını Değiştirme (KATILIMCI_ID_UST_SINIRI)")
    add_p(
        "Yönerge 7.2 maddesi uyarınca kayit/store.py dosyasındaki doğrulama kuralı incelenmiştir. "
        "Başlangıç değeri 999999 olan KATILIMCI_ID_UST_SINIRI sabiti 1000 olarak güncellenmiş ve kayıt servisi "
        "docker compose up --build -d kayit komutuyla yeniden derlenerek devreye alınmıştır."
    )
    add_bullet("Değiştirilen Dosya ve Satır: kayit/store.py dosyasında 'KATILIMCI_ID_UST_SINIRI = 999999' satırı 'KATILIMCI_ID_UST_SINIRI = 1000' olarak değiştirilmiştir.")
    add_bullet("Beklenen Davranış: Değişiklik sonrası katilimciId=1001 değerli isteklerin 400 Bad Request ve KATILIMCI_SINIRI hata kodu ile reddedilmesi; sınır dahilindeki (örn. 500) isteklerin ise 201 Created ile onaylanması beklenmektedir.")
    add_bullet("Test ve Gözlem: Yapılan sınamada katilimciId=1001 isteği 400 Bad Request (KATILIMCI_SINIRI) üretmiş; katilimciId=500 isteği ise 201 Created yanıtı alarak başarıyla kaydedilmiştir.")

    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/15_kod_degisikligi_ve_sinir_testi.png",
        "Kod değişikliği, imajın yeniden derlenmesi ve sınır aşımı (400) ile sınır içi (201) test sonuçları"
    )
    add_p(
        "Doğrulama testinin ardından kod sabiti tekrar 999999 değerine geri alınmış ve servis eski kararlı haline getirilmiştir."
    )

    # ==================== BÖLÜM 6 ====================
    add_h1("6. İLERİ DENEYLER: GEÇERSİZ MESAJ VE DLQ (DEAD LETTER QUEUE)")
    add_p(
        "Yönergenin 8.2 maddesi kapsamında, bozuk ve şema kuralını bozan bir mesaj sisteme iletildiğinde kuyruk mimarisinin "
        "nasıl tepki verdiği incelenmiştir. scripts/gecersiz_mesaj.py aracı çalıştırılarak RabbitMQ'ya zorunlu alanları eksik "
        "geçersiz bir bildirim iletisi bırakılmıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/16_dlq_gecersiz_mesaj_deneyi.png",
        "Geçersiz mesajın tüketici tarafından reddedilerek hafta7.basarisiz (DLQ) kuyruğuna aktarılması"
    )
    add_p(
        "Tüketici servisi gelen mesajın zorunlu alanlarını doğrulamış, 'GECERSIZ_IS' uyarısı üreterek mesajı ana kuyruktan "
        "çıkarmış ve hafta7.basarisiz (DLQ) kuyruğuna yönlendirmiştir. RabbitMQ üzerinde list_queues çıktısında basarisiz kuyruğunda "
        "1 mesajın izole edildiği görülmektedir. Bu mekanizma, hatalı mesajların (poison pills) ana işlem hattını kilitlemesini "
        "ve sonsuz döngü yaratmasını tamamen engellemektedir."
    )

    # ==================== BÖLÜM 7 ====================
    add_h1("7. OTOMATİK ENTEGRASYON VE SÖZLEŞME TESTLERİ")
    add_p(
        "Sistemin bütünsel kararlılığı yönergenin 9. bölümünde belirtilen iki otomatik kontrol aracı ile doğrulanmıştır:"
    )

    add_h2("7.1 Uçtan Uca Entegrasyon Testi (smoke_test.py)")
    add_p(
        "scripts/smoke_test.py aracı; yeni bir kayıt açma, RabbitMQ üzerinden mesajın aktarılmasını bekleme, "
        "çift kaydın engellenmesini denetleme ve mükerrer bildirim işleme sürecini tek bir komutla canlı ortamda test eder."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/17_smoke_test_basarili.png",
        "Canlı ortamda uçtan uca smoke test başarı çıktısı (BASARILI)"
    )

    add_h2("7.2 Birim ve HTTP Sözleşme Testleri (17 Test)")
    add_p(
        "tests klasöründeki 17 kapsamlı birim ve sözleşme testi Docker konteyneri içerisinde çalıştırılmıştır."
    )
    add_image_evidence(
        "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/Hafta7_Rapor_Calismasi/screenshots/18_unit_tests_17_ok.png",
        "17 birim ve sözleşme testinin tamamından eksiksiz OK çıktısı alınmıştır"
    )
    add_p(
        "Test paketi eşzamanlı kayıtları, outbox aktarım hatalarında rollback mekanizmasını, HTTP durum kodlarını ve "
        "idempotent veritabanı kilitlerini denetlemiş ve 17 testin 17'si de başarıyla geçmiştir."
    )

    # ==================== BÖLÜM 8 ====================
    add_h1("8. GENEL DEĞERLENDİRME VE SONUÇ")
    add_p(
        "Hafta 7 yerel uygulama çalışmasında modern bulut mimarilerine ait üç temel tasarım deseni başarıyla deneyimlenmiştir:\n"
        "1. İletişim Ayrımı ve Esneklik (Temporal Decoupling): Bildirim servisinin çökmesi veya çevrimdışı kalması, kayıt servisini "
        "etkilememiştir. İstemci 201 Created yanıtını anında almış; mesajlar RabbitMQ tamponunda tutulup servis açıldığında sırayla işlenmiştir.\n"
        "2. Transactional Outbox Deseni: Veritabanı işlemi ile kuyruğa mesaj atma işlemi iki ayrı dünyadır. Outbox tablosu sayesinde "
        "veritabanı commit edilmeden mesajın kaybolması veya mesaj atılıp veritabanının rollback olması gibi çift taraflı tutarsızlıklar "
        "tamamen ortadan kaldırılmıştır.\n"
        "3. İdempotentlik ve DLQ Güvenliği: Ağ gecikmeleri nedeniyle mükerrer gelen mesajlar sistemi bozmamış, tek satır bütünlüğü "
        "korunmuştur. Hatalı ve format dışı iletiler ise Dead Letter Queue (DLQ) mekanizması ile ana işlem hattından izole edilmiştir."
    )
    add_p(
        "Sonuç olarak; sistemin hem yerel testleri hem de otomatik kalite kontrol araçları başarıyla tamamlanmış olup "
        "tüm çalışma hedeflerine eksiksiz ulaşılmıştır."
    )

    # Raporu kaydet
    out_docx = "/home/arch/Dersler/26-27-Guz/Bulut-Bilisim/16008122022_Arda_Kumartaslioglu_Hafta7_Rapor.docx"
    doc.save(out_docx)
    print(f"[OK] Report generated at: {out_docx}")

if __name__ == "__main__":
    create_report()
