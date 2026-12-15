# Lab - SQL Joins على قاعدة sales_lab

الملف: `sales_lab.db` (SQLite). اكتب Query لكل سؤال وقارن عدد الصفوف وأول الصفوف بالمتوقع. الإيراد دايماً = `quantity * unit_price * (1 - discount)`.

الجداول: `branches`, `salespersons` (manager_id بيشاور على نفس الجدول), `clients`, `categories`, `products`, `sales`, `sale_items`.

> Q20 محتاج FULL OUTER JOIN (شغال في SQLite 3.39+ و DBeaver مع SQLite). في MySQL بتعمله بـ LEFT JOIN UNION RIGHT JOIN.

---

## Q01. كل الفروع مرتبة من الأقدم للأحدث

- الأعمدة المتوقعة: `branch_name, city, opened_date`
- عدد الصفوف المتوقع: **6**
- أول الصفوف: Nasr City , Cairo , 2022-03-01 | Maadi , Cairo , 2022-09-15 | Dokki , Giza , 2023-02-01

## Q02. المدن المختلفة اللي فيها عملاء (من غير تكرار)

- الأعمدة المتوقعة: `city`
- عدد الصفوف المتوقع: **8**
- أول الصفوف: Alexandria | Asyut | Cairo

## Q03. منتجات Laptops أو Phones (category 1 أو 2) سعرها من 5,000 لـ 20,000، من الأغلى للأرخص

- الأعمدة المتوقعة: `product_name, category_id, unit_price`
- عدد الصفوف المتوقع: **7**
- أول الصفوف: Nova X2 , 2 , 19,000 | Slim 13 , 1 , 18,500 | Nova X1 , 2 , 14,000

## Q04. العملاء 'Company' من Cairo أو Giza واسمهم بيبدأ بـ Nile

- الأعمدة المتوقعة: `client_id, client_name, city`
- عدد الصفوف المتوقع: **7**
- أول الصفوف: 115 , Nile Tech , Giza | 134 , Nile Supplies , Cairo | 167 , Nile Solutions , Cairo

## Q05. أغلى 5 منتجات (الاسم والسعر)

- الأعمدة المتوقعة: `product_name, unit_price`
- عدد الصفوف المتوقع: **5**
- أول الصفوف: Studio 17 , 48,000 | Fold Z , 41,000 | Titan Max , 33,000

## Q06. عدد فواتير 2026 وعدد الفواتير اللي من غير عميل (Walk-in)

- الأعمدة المتوقعة: `invoices_2026, walk_in`
- عدد الصفوف المتوقع: **1**
- أول الصفوف: 2311 , 179

## Q07. عدد العملاء في كل مدينة، المدن اللي فيها أكتر من 50 عميل بس، من الأكبر للأصغر

- الأعمدة المتوقعة: `city, clients`
- عدد الصفوف المتوقع: **3**
- أول الصفوف: Cairo , 179 | Giza , 104 | Alexandria , 86

## Q08. كل منتج مع اسم الـ Category بتاعه (INNER JOIN)، مرتبين بالـ Category ثم الاسم

- الأعمدة المتوقعة: `product_name, category_name, unit_price`
- عدد الصفوف المتوقع: **52**
- أول الصفوف: Charger 65W , Accessories , 780 | Headset , Accessories , 1,750 | Laptop Bag , Accessories , 650

## Q09. عدد فواتير كل بائع مع اسم فرعه، أعلى 5 بائعين

- الأعمدة المتوقعة: `full_name, branch_name, invoices`
- عدد الصفوف المتوقع: **5**
- أول الصفوف: Karim Khaled Nabil , Nasr City , 237 | Tarek Mahmoud Hassan , Maadi , 227 | Mohamed Karim Gamal , Maadi , 214

## Q10. إيراد كل فرع (الكمية × السعر × (1 - الخصم))، أحسن فرع في الأول

- الأعمدة المتوقعة: `branch_name, revenue`
- عدد الصفوف المتوقع: **5**
- أول الصفوف: Nasr City , 19,979,815 | Dokki , 16,169,815 | Maadi , 15,934,500

## Q11. أحسن 5 منتجات إيراد مع اسم الـ Category

- الأعمدة المتوقعة: `product_name, category_name, revenue`
- عدد الصفوف المتوقع: **5**
- أول الصفوف: Titan Max , Phones , 7,901,850 | Nova X2 , Phones , 5,691,450 | Pro 15 , Laptops , 5,350,600

## Q12. إيراد كل Category حتى اللي ما اتباعش منها حاجة (يظهر بصفر)

- الأعمدة المتوقعة: `category_name, revenue`
- عدد الصفوف المتوقع: **9**
- أول الصفوف: Phones , 22,397,210 | Laptops , 19,700,325 | Tablets , 10,900,635

## Q13. العملاء اللي عمرهم ما اشتروا (LEFT JOIN + IS NULL)، عددهم وأول 5 بالاسم

- الأعمدة المتوقعة: `client_id, client_name, city`
- عدد الصفوف المتوقع: **40**
- أول الصفوف: 481 , Youssef Ali Gamal , Alexandria | 482 , Sara Mahmoud Fathy , Giza | 483 , Mohamed Mahmoud Fathy , Cairo

## Q14. المنتجات اللي عمرها ما اتباعت مع اسم الـ Category

- الأعمدة المتوقعة: `product_name, category_name`
- عدد الصفوف المتوقع: **2**
- أول الصفوف: Pulse 7 , Phones | VR Headset , Gaming

## Q15. البائعين اللي ملهمش ولا فاتورة مع اسم الفرع وتاريخ التعيين

- الأعمدة المتوقعة: `full_name, branch_name, hire_date`
- عدد الصفوف المتوقع: **2**
- أول الصفوف: Hala Omar Soliman , Dokki , 2026-11-25 | Mona Tarek Adel , Mansoura Center , 2026-12-01

## Q16. كل بائع واسم مديره (SELF JOIN) (للبائعين اللي ليهم مدير بس)

- الأعمدة المتوقعة: `salesperson_id, salesperson, manager`
- عدد الصفوف المتوقع: **26**
- أول الصفوف: 6 , Nour Khaled Hassan , Karim Hassan Mostafa | 7 , Hassan Ali Ibrahim , Karim Hassan Mostafa | 8 , Mona Ali Farouk , Karim Hassan Mostafa

## Q17. كل تركيبة فرع × Category (CROSS JOIN)، كام صف؟

- الأعمدة المتوقعة: `branch_name, category_name`
- عدد الصفوف المتوقع: **54**
- أول الصفوف: Nasr City , Laptops | Nasr City , Phones | Nasr City , Tablets

## Q18. الفروع اللي ما بعتش ولا فاتورة (RIGHT أو LEFT JOIN من الفروع)

- الأعمدة المتوقعة: `branch_name, opened_date`
- عدد الصفوف المتوقع: **1**
- أول الصفوف: Tanta Mall , 2026-11-20

## Q19. بائعين إيرادهم أعلى من 3,000,000 (JOIN + GROUP BY + HAVING) مع اسم الفرع

- الأعمدة المتوقعة: `full_name, branch_name, revenue`
- عدد الصفوف المتوقع: **6**
- أول الصفوف: Karim Khaled Nabil , Nasr City , 4,112,361 | Mohamed Karim Gamal , Maadi , 3,446,596 | Laila Mohamed Ibrahim , Dokki , 3,442,910

## Q20. (FULL JOIN) كل الصفوف اللي من غير مقابل بين clients وsales: عملاء ما اشتروش + فواتير من غير عميل

- الأعمدة المتوقعة: `client_id, sale_id`
- عدد الصفوف المتوقع: **398**
- أول الصفوف: 481 , NULL | 482 , NULL | 483 , NULL
