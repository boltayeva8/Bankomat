"""
Bankomat tizimi — OOP (Object-Oriented Programming) asosida.
Encapsulation tamoyili qo'llanilgan.
Funksiyalar: Login, Balansni ko'rish, Pul yechish, Pul qo'shish.
"""


# ==================== Hisob (Account) klassi ====================

class Hisob:
    """
    Foydalanuvchining bank hisobini ifodalaydi.
    Encapsulation: balans va pin-kod tashqaridan to'g'ridan-to'g'ri o'zgartirilmaydi.
    """

    def __init__(self, ism, hisob_raqami, pin_kod, balans=0):
        self.__ism = ism                    # Private: foydalanuvchi ismi
        self.__hisob_raqami = hisob_raqami  # Private: hisob raqami
        self.__pin_kod = pin_kod            # Private: PIN-kod
        self.__balans = balans              # Private: balans

    # --------------- Getter metodlari ---------------

    @property
    def ism(self):
        """Foydalanuvchi ismini qaytaradi."""
        return self.__ism

    @property
    def hisob_raqami(self):
        """Hisob raqamini qaytaradi."""
        return self.__hisob_raqami

    @property
    def balans(self):
        """Joriy balansni qaytaradi."""
        return self.__balans

    # --------------- Asosiy metodlar ---------------

    def pin_tekshirish(self, kiritilgan_pin):
        """PIN-kodni tekshiradi. True yoki False qaytaradi."""
        return self.__pin_kod == kiritilgan_pin

    def pul_qo_shish(self, miqdor):
        """
        Hisobga pul qo'shish.
        Raises:
            ValueError: miqdor manfiy yoki 0 bo'lsa.
        """
        if miqdor <= 0:
            raise ValueError("Miqdor 0 dan katta bo'lishi kerak!")
        self.__balans += miqdor
        return self.__balans

    def pul_yechish(self, miqdor):
        """
        Hisobdan pul yechish.
        Raises:
            ValueError: miqdor manfiy yoki 0 bo'lsa.
            ValueError: balans yetarli bo'lmasa.
        """
        if miqdor <= 0:
            raise ValueError("Miqdor 0 dan katta bo'lishi kerak!")
        if miqdor > self.__balans:
            raise ValueError(
                f"Mablag' yetarli emas! Joriy balans: {self.__balans:,.0f} so'm"
            )
        self.__balans -= miqdor
        return self.__balans

    def __str__(self):
        """Hisob haqida qisqacha ma'lumot."""
        return f"👤 {self.__ism} | Hisob: {self.__hisob_raqami} | Balans: {self.__balans:,.0f} so'm"


# ==================== Bankomat klassi ====================

class Bankomat:
    """
    Bankomat tizimi.
    Foydalanuvchilarni boshqaradi: ro'yxatdan o'tkazish, login, amallar.
    """

    def __init__(self):
        self.__hisoblar = {}       # {hisob_raqami: Hisob} lug'ati
        self.__joriy_hisob = None  # Hozirda tizimga kirgan foydalanuvchi
        self.__urinishlar = 3      # PIN kiritish uchun maksimal urinishlar

        # Demo foydalanuvchilarni qo'shish
        self.__demo_hisoblar_yaratish()

    def __demo_hisoblar_yaratish(self):
        """Tizimga namuna hisoblar qo'shadi."""
        demo_hisoblar = [
            Hisob("Abdulloh Karimov",  "8600 1234 5678 9012", "1234", 1_500_000),
            Hisob("Madina Rashidova",  "8600 9876 5432 1098", "5678", 3_200_000),
            Hisob("Jasur Toshmatov",   "8600 1111 2222 3333", "0000", 750_000),
        ]
        for hisob in demo_hisoblar:
            self.__hisoblar[hisob.hisob_raqami] = hisob

    # --------------- Autentifikatsiya ---------------

    def login(self):
        """
        Foydalanuvchini tizimga kiritish (autentifikatsiya).
        3 marta noto'g'ri PIN kiritilsa, tizim bloklaydi.
        Returns:
            True — muvaffaqiyatli kirilsa, False — aks holda.
        """
        print("\n" + "=" * 50)
        print("         🔐  TIZIMGA KIRISH  🔐")
        print("=" * 50)

        hisob_raqami = input("\n  Karta raqamini kiriting: ").strip()

        if hisob_raqami not in self.__hisoblar:
            print("\n  ❌ Bunday karta raqami topilmadi!")
            return False

        hisob = self.__hisoblar[hisob_raqami]

        for urinish in range(self.__urinishlar, 0, -1):
            pin = input(f"  PIN-kodni kiriting ({urinish} urinish qoldi): ").strip()

            if hisob.pin_tekshirish(pin):
                self.__joriy_hisob = hisob
                print(f"\n  ✅ Xush kelibsiz, {hisob.ism}!")
                return True
            else:
                print("  ⚠ Noto'g'ri PIN-kod!")

        print("\n  🚫 3 marta noto'g'ri kiritdingiz. Karta bloklandi!")
        return False

    def logout(self):
        """Tizimdan chiqish."""
        if self.__joriy_hisob:
            print(f"\n  👋 {self.__joriy_hisob.ism}, tizimdan chiqdingiz.")
            self.__joriy_hisob = None

    # --------------- Bankomat amallari ---------------

    def balansni_korish(self):
        """Joriy balansni ekranga chiqaradi."""
        print("\n  ╔══════════════════════════════════════╗")
        print(f"  ║  💰 Balans: {self.__joriy_hisob.balans:>15,.0f} so'm  ║")
        print("  ╚══════════════════════════════════════╝")

    def pul_yechish_amali(self):
        """Pul yechish jarayoni."""
        print(f"\n  💰 Joriy balans: {self.__joriy_hisob.balans:,.0f} so'm")

        # Tez summalar
        print("\n  Tez summalar:")
        tez_summalar = [50_000, 100_000, 200_000, 500_000, 1_000_000]
        for i, summa in enumerate(tez_summalar, 1):
            print(f"    {i}. {summa:>10,.0f} so'm")
        print(f"    6. Boshqa miqdor")

        tanlov = input("\n  Tanlang (1-6): ").strip()

        try:
            if tanlov in ("1", "2", "3", "4", "5"):
                miqdor = tez_summalar[int(tanlov) - 1]
            elif tanlov == "6":
                miqdor_str = input("  Miqdorni kiriting (so'm): ").strip()
                miqdor = float(miqdor_str)
            else:
                print("  ⚠ Noto'g'ri tanlov!")
                return

            yangi_balans = self.__joriy_hisob.pul_yechish(miqdor)
            print(f"\n  ✅ {miqdor:,.0f} so'm muvaffaqiyatli yechildi!")
            print(f"  💰 Qolgan balans: {yangi_balans:,.0f} so'm")

        except ValueError as xato:
            print(f"\n  ❌ {xato}")

    def pul_qo_shish_amali(self):
        """Pul qo'shish jarayoni."""
        print(f"\n  💰 Joriy balans: {self.__joriy_hisob.balans:,.0f} so'm")

        try:
            miqdor_str = input("  Qo'shmoqchi bo'lgan miqdorni kiriting (so'm): ").strip()
            miqdor = float(miqdor_str)

            yangi_balans = self.__joriy_hisob.pul_qo_shish(miqdor)
            print(f"\n  ✅ {miqdor:,.0f} so'm muvaffaqiyatli qo'shildi!")
            print(f"  💰 Yangi balans: {yangi_balans:,.0f} so'm")

        except ValueError as xato:
            print(f"\n  ❌ {xato}")

    def hisob_malumotlari(self):
        """Joriy hisob haqida to'liq ma'lumot."""
        print("\n  ╔══════════════════════════════════════╗")
        print("  ║        📋  HISOB MA'LUMOTLARI        ║")
        print("  ╠══════════════════════════════════════╣")
        print(f"  ║  👤 Ism:    {self.__joriy_hisob.ism:<24} ║")
        print(f"  ║  💳 Karta:  {self.__joriy_hisob.hisob_raqami:<24} ║")
        print(f"  ║  💰 Balans: {self.__joriy_hisob.balans:>15,.0f} so'm   ║")
        print("  ╚══════════════════════════════════════╝")

    # --------------- Menyu ---------------

    def menyu_korsatish(self):
        """Asosiy menyuni chiqarish."""
        print("\n" + "=" * 50)
        print("          🏧  BANKOMAT MENYUSI  🏧")
        print("=" * 50)
        print("    1. 💰 Balansni ko'rish")
        print("    2. 💸 Pul yechish")
        print("    3. 💵 Pul qo'shish")
        print("    4. 📋 Hisob ma'lumotlari")
        print("    5. 🔄 Boshqa hisobga o'tish")
        print("    0. 🚪 Chiqish")
        print("=" * 50)

    def ishga_tushirish(self):
        """Bankomatning asosiy sikli."""
        print("\n" + "🏧" * 25)
        print("       BANKOMAT TIZIMIGA XUSH KELIBSIZ!")
        print("🏧" * 25)

        print("\n  📌 Demo hisoblar:")
        print("  ┌────────────────────────────────────────────────┐")
        print("  │  Karta: 8600 1234 5678 9012  │  PIN: 1234     │")
        print("  │  Karta: 8600 9876 5432 1098  │  PIN: 5678     │")
        print("  │  Karta: 8600 1111 2222 3333  │  PIN: 0000     │")
        print("  └────────────────────────────────────────────────┘")

        while True:
            # Login qilish
            if not self.__joriy_hisob:
                if not self.login():
                    davom = input("\n  Qayta urinishni xohlaysizmi? (ha/yo'q): ").strip().lower()
                    if davom in ("yo'q", "yoq", "y", "n", "no"):
                        break
                    continue

            # Menyu ko'rsatish va amalni bajarish
            self.menyu_korsatish()
            tanlov = input("\n  Amalni tanlang (0-5): ").strip()

            if tanlov == "1":
                self.balansni_korish()

            elif tanlov == "2":
                self.pul_yechish_amali()

            elif tanlov == "3":
                self.pul_qo_shish_amali()

            elif tanlov == "4":
                self.hisob_malumotlari()

            elif tanlov == "5":
                self.logout()
                continue

            elif tanlov == "0":
                self.logout()
                print("\n  🏧 Bankomat tizimi yopildi. Rahmat!")
                break

            else:
                print("\n  ⚠ Noto'g'ri tanlov! 0 dan 5 gacha raqam kiriting.")

        print()


# ==================== Dasturni ishga tushirish ====================

if __name__ == "__main__":
    bankomat = Bankomat()
    bankomat.ishga_tushirish()
