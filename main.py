import os
import sqlite3

# Ma'lumotlar bazasi faylining yo'lini joriy papkaga bog'lash
BAZA_YOLI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vazifalar.db")


def ulanish_olish():
    """Ma'lumotlar bazasiga ulanishni qaytaradi."""
    return sqlite3.connect(BAZA_YOLI)


def jadval_yaratish():
    """Agar mavjud bo'lmasa, 'vazifalar' jadvalini yaratadi."""
    try:
        with ulanish_olish() as ulanish:
            kursor = ulanish.cursor()
            kursor.execute(
                """
                CREATE TABLE IF NOT EXISTS vazifalar (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    dan TEXT NOT NULL,
                    vazifa_muddati TEXT NOT NULL,
                    bajarildi INTEGER NOT NULL DEFAULT 0
                )
                """
            )
            ulanish.commit()
    except sqlite3.Error as xato:
        # Xatolikni yashirmasdan foydalanuvchiga ko'rsatish va yuqoriga uzatish
        print(f"Jadval yaratishda ma'lumotlar bazasi xatoligi: {xato}")
        raise


def vazifa_qoshish():
    """Yangi vazifani ma'lumotlar bazasiga qo'shadi."""
    dan = input("Vazifa (dan): ").strip()
    if not dan:
        print("Xatolik: Vazifa matni bo'sh bo'lishi mumkin emas.")
        return

    vazifa_muddati = input("Vazifa muddati (masalan, 2026-12-20): ").strip()
    if not vazifa_muddati:
        print("Xatolik: Vazifa muddati bo'sh bo'lishi mumkin emas.")
        return

    try:
        with ulanish_olish() as ulanish:
            kursor = ulanish.cursor()
            kursor.execute(
                """
                INSERT INTO vazifalar (dan, vazifa_muddati, bajarildi)
                VALUES (?, ?, 0)
                """,
                (dan, vazifa_muddati),
            )
            ulanish.commit()
            print("Vazifa muvaffaqiyatli qo'shildi.")
    except sqlite3.Error as xato:
        print(f"Vazifa qo'shishda xatolik yuz berdi: {xato}")
        raise


def vazifalar_royxati():
    """Barcha vazifalar ro'yxatini ekranga chiqaradi."""
    try:
        with ulanish_olish() as ulanish:
            kursor = ulanish.cursor()
            kursor.execute(
                "SELECT id, dan, vazifa_muddati, bajarildi FROM vazifalar ORDER BY id ASC"
            )
            satrlar = kursor.fetchall()

        if not satrlar:
            print("Hozircha vazifalar ro'yxati bo'sh.")
            return

        print("\n--- Vazifalar ro'yxati ---")
        for vazifa_id, dan, muddat, bajarildi in satrlar:
            holat = "Bajarildi" if bajarildi == 1 else "Bajarilmagan"
            print(f"ID: {vazifa_id} | Dan: {dan} | Muddati: {muddat} | Holati: {holat}")
    except sqlite3.Error as xato:
        print(f"Ro'yxatni olishda xatolik yuz berdi: {xato}")
        raise


def butun_son_olish(sorov):
    """Foydalanuvchidan musbat butun son oladi; harf yoki bo'sh Enter kiritilsa xatoni ko'rsatib None qaytaradi."""
    qiymat = input(sorov).strip()
    if not qiymat:
        print("Xatolik: Bo'sh Enter kiritildi. Iltimos, raqam kiriting.")
        return None

    try:
        son = int(qiymat)
    except ValueError as xato:
        print(f"Xatolik: Raqam o'rniga noto'g'ri qiymat kiritildi ({xato}).")
        return None

    if son <= 0:
        print("Xatolik: ID 0 dan katta musbat son bo'lishi kerak.")
        return None

    return son


def bajarildi_deb_belgilash():
    """Berilgan ID bo'yicha vazifani bajarilgan deb belgilaydi."""
    vazifa_id = butun_son_olish("Bajarilgan deb belgilash uchun vazifa ID sini kiriting: ")
    if vazifa_id is None:
        return

    try:
        with ulanish_olish() as ulanish:
            kursor = ulanish.cursor()
            # Faqat ko'rsatilgan ID li vazifani yangilash (WHERE sharti bilan)
            kursor.execute(
                "UPDATE vazifalar SET bajarildi = 1 WHERE id = ?",
                (vazifa_id,),
            )
            ulanish.commit()

            if kursor.rowcount == 0:
                print(f"Xatolik: ID={vazifa_id} bo'lgan vazifa topilmadi.")
            else:
                print(f"ID={vazifa_id} vazifa bajarildi deb belgilandi.")
    except sqlite3.Error as xato:
        print(f"Vazifani yangilashda xatolik yuz berdi: {xato}")
        raise


def vazifa_ochirish():
    """Berilgan ID bo'yicha vazifani bazadan o'chiradi."""
    vazifa_id = butun_son_olish("O'chirish uchun vazifa ID sini kiriting: ")
    if vazifa_id is None:
        return

    try:
        with ulanish_olish() as ulanish:
            kursor = ulanish.cursor()
            # Faqat ko'rsatilgan ID li vazifani o'chirish (WHERE sharti bilan)
            kursor.execute("DELETE FROM vazifalar WHERE id = ?", (vazifa_id,))
            ulanish.commit()

            if kursor.rowcount == 0:
                print(f"Xatolik: ID={vazifa_id} bo'lgan vazifa topilmadi.")
            else:
                print(f"ID={vazifa_id} vazifa muvaffaqiyatli o'chirildi.")
    except sqlite3.Error as xato:
        print(f"Vazifani o'chirishda xatolik yuz berdi: {xato}")
        raise


def asosiy_menyu():
    """Foydalanuvchi uchun asosiy cheksiz menyuni ishga tushiradi."""
    jadval_yaratish()

    while True:
        print("\n=== Vazifalar boshqaruvi ===")
        print("1. Vazifa qo'shish")
        print("2. Vazifalar ro'yxati")
        print("3. Bajarildi deb belgilash")
        print("4. Vazifani o'chirish")
        print("5. Chiqish")

        try:
            tanlov = input("Tanlovingizni kiriting (1-5): ").strip()
        except (KeyboardInterrupt, EOFError) as xato:
            print(f"\nKiritish to'xtatildi ({type(xato).__name__}). Dasturdan chiqildi.")
            break

        if not tanlov:
            print("Xatolik: Bo'sh Enter kiritildi. Iltimos, 1 dan 5 gacha raqam kiriting.")
        elif tanlov == "1":
            vazifa_qoshish()
        elif tanlov == "2":
            vazifalar_royxati()
        elif tanlov == "3":
            bajarildi_deb_belgilash()
        elif tanlov == "4":
            vazifa_ochirish()
        elif tanlov == "5":
            print("Dasturdan chiqildi.")
            break
        else:
            print("Noto'g'ri tanlov! Iltimos, 1 dan 5 gacha raqam kiriting.")


if __name__ == "__main__":
    asosiy_menyu()
