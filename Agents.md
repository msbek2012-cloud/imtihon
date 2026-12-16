# Loyiha qoidalari (Agents.md)

Ushbu fayl loyiha ustida ishlashda amal qilinishi shart bo'lgan asosiy qoidalarni belgilaydi.

## 1. Izohlar o'zbek tilida bo'lishi kerak
- Koddagi barcha tushuntirishlar, funksiyalar va sinflar uchun yozilgan izohlar (kommentariyalar) faqat o'zbek tilida yozilishi shart.
- Izohlar qisqa, aniq va kodning nima maqsadda yozilganini tushunarli qilib ochib berishi kerak.

## 2. Ma'lumotlar bazasi va jadval nomlari
- Ma'lumotlar bazasi (database) va jadvallar (tables) nomlari aniq, izchil va yagona standart (masalan, `snake_case`) asosida nomlanishi kerak.
- Jadval nomlari ko'plik shaklida (masalan, `users`, `orders`, `products`) yoki loyihada kelishilgan qat'iy qolipda yozilishi va qisqartmalardan qochilishi lozim.
- Baza va jadval nomlarini o'zgartirishdan oldin mavjud struktura bilan mosligini tekshirish shart.

## 3. Xatolarni yashirmaslik
- Yuzaga kelgan xatoliklarni (`try/catch`, bo'sh `except` bloklari yoki jimjimador `fallback`lar orqali) yashirmaslik va yutib yubormaslik kerak.
- Har bir xato aniq log qilinishi yoki tegishli xato xabari bilan yuqoriga uzatilishi lozim, toki muammoning asl sababini tez va oson aniqlash mumkin bo'lsin.

## 4. Loyihani ishga tushirmaslik
- Kod yozilgandan yoki tahrirlangandan so'ng serverni, loyihani yoki ilovani ruxsatsiz avtomatik ishga tushirmaslik (run qilmaslik) kerak.
- Faqat so'ralgan fayl va kod o'zgarishlarini tayyorlab berish bilan cheklanish, ishga tushirishni esa foydalanuvchining o'ziga qoldirish shart.
