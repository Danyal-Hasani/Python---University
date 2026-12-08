# 🔷 Geometric Shapes | رسم اشکال هندسی در کنسول

برنامه‌ای **شی‌گرا (OOP)** با پایتون برای رسم اشکال هندسی با کاراکتر در کنسول و محاسبه‌ی **مساحت** و **محیط** هر شکل.

بدون GUI و بدون هیچ کتابخانه‌ی گرافیکی یا خارجی؛ فقط پایتون استاندارد.

## ✨ ویژگی‌ها

- کلاس والد انتزاعی `GeometricShape` و چهار کلاس فرزند: مثلث، مربع، مستطیل و دایره
- محاسبه‌ی مساحت و محیط برای هر شکل
- رسم شکل در کنسول با **کاراکتر دلخواه**
- منوی تعاملی با ورودی‌گیری و اعتبارسنجی
- بخش **راهنما / آموزش** داخل خود برنامه
- متن‌های نمایشی به صورت **فینگلیش**
- بدون نیاز به نصب هیچ پکیجی

## 🧱 ساختار کلاس‌ها

```mermaid
classDiagram
    class GeometricShape {
        <<abstract>>
        +name
        +char
        +area()
        +perimeter()
        +draw()
        +display()
    }
    class Triangle {
        +base
        +height
    }
    class Square {
        +side
    }
    class Rectangle {
        +width
        +height
    }
    class Circle {
        +radius
    }
    GeometricShape <|-- Triangle
    GeometricShape <|-- Square
    GeometricShape <|-- Rectangle
    GeometricShape <|-- Circle
```

### کلاس والد: `GeometricShape`

| عضو | نوع | توضیح |
|---|---|---|
| `name` | attribute | نام شکل |
| `char` | attribute | کاراکتری که شکل با آن رسم می‌شود |
| `area()` | متد انتزاعی | محاسبه‌ی مساحت |
| `perimeter()` | متد انتزاعی | محاسبه‌ی محیط |
| `draw()` | متد انتزاعی | ساخت متن شکل با کاراکتر انتخابی |
| `display()` | متد | نمایش شکل، مساحت و محیط در کنسول |

### کلاس‌های فرزند

| کلاس | شکل | attributeها | مساحت | محیط |
|---|---|---|---|---|
| `Triangle` | مثلث (متساوی‌الساقین) | `base`, `height` | ½ × قاعده × ارتفاع | قاعده + ۲ × ساق |
| `Square` | مربع | `side` | ضلع² | ۴ × ضلع |
| `Rectangle` | مستطیل | `width`, `height` | عرض × طول | ۲ × (عرض + طول) |
| `Circle` | دایره | `radius` | π × شعاع² | ۲ × π × شعاع |

در مثلث، طول ساق از رابطه‌ی `sqrt((base/2)² + height²)` به دست می‌آید.

## 📋 پیش‌نیاز

- Python نسخه‌ی **3.8** یا بالاتر

## 🚀 اجرا

```bash
python shapes.py
```

در ویندوز اگر دستور بالا کار نکرد از `py shapes.py` و در مک و لینوکس از `python3 shapes.py` استفاده کنید.

## 🖥️ منوی برنامه

```
========== Resm-e Ashkal-e Hendesi ==========
  1. Mosalas   (Triangle)
  2. Morabba   (Square)
  3. Mostatil  (Rectangle)
  4. Dayere    (Circle)
  5. Namayesh-e hame-ye ashkal
  6. Rahnama / Amoozesh (Help)
  0. Khorooj
```

برای هر شکل، ابعاد و کاراکتر رسم پرسیده می‌شود. با زدن Enter کاراکتر پیش‌فرض استفاده می‌شود. گزینه‌ی `6` راهنمای برنامه را باز می‌کند که شامل ساختار کلاس‌ها، فرمول‌ها، مفاهیم OOP و نحوه‌ی استفاده در کد است.

## 📸 نمونه خروجی

```
=== Mosalas (Karakter: '*') ===
    *
   ***
  *****
 *******
*********
Masahat : 22.50
Mohit   : 22.45
```

```
=== Dayere (Karakter: 'o') ===
      o
  ooooooooo
 ooooooooooo
ooooooooooooo
 ooooooooooo
  ooooooooo
      o
Masahat : 28.27
Mohit   : 18.85
```

## 🧩 استفاده به‌عنوان ماژول

```python
from shapes import Triangle, Square, Rectangle, Circle

t = Triangle(base=9, height=5, char="*")
t.display()                 # رسم + مساحت + محیط

s = Square(side=4, char="#")
print(s.area())             # 16
print(s.perimeter())        # 16
print(s.draw())             # فقط متن شکل
```

### چندریختی (Polymorphism)

```python
shapes = [Square(3), Circle(2), Rectangle(5, 2)]

for shape in shapes:
    shape.display()         # هر شکل خودش را رسم می‌کند
```

## ➕ افزودن شکل جدید

از `GeometricShape` ارث ببرید و سه متد انتزاعی را پیاده‌سازی کنید:

```python
class MyShape(GeometricShape):
    def __init__(self, size, char="*"):
        super().__init__("MyShape", char)
        self._check_positive(size=size)
        self.size = size

    def area(self):
        ...

    def perimeter(self):
        ...

    def draw(self):
        ...  # باید یک رشته‌ی چندخطی برگرداند
```

## 📁 ساختار پروژه

```
.
├── shapes.py    # کد برنامه
└── README.md    # توضیحات
```

## 🎓 مفاهیم OOP در این پروژه

- **ارث‌بری (Inheritance):** چهار شکل از `GeometricShape` ارث می‌برند.
- **چندریختی (Polymorphism):** فراخوانی `display()` روی همه‌ی اشکال، با رفتار متفاوت برای هر کدام.
- **انتزاع (Abstraction):** `GeometricShape` با `ABC` و `@abstractmethod` تعریف شده و مستقیماً قابل ساخت نیست.
- **کپسوله‌سازی (Encapsulation):** اعتبارسنجی ابعاد (مثبت بودن) داخل خود کلاس‌ها انجام می‌شود.
