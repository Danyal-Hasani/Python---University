"""
برنامه شی‌گرا برای رسم اشکال هندسی در کنسول (بدون GUI و کتابخانه گرافیکی)
تمام متن‌های نمایشی به صورت فینگلیش هستند و بخش راهنما (Rahnama) دارد.

ساختار:
    GeometricShape (کلاس والد انتزاعی)
     ├── Triangle   (مثلث)
     ├── Square     (مربع)
     ├── Rectangle  (مستطیل)
     └── Circle     (دایره)
"""

import math
from abc import ABC, abstractmethod


# ----------------------------------------------------------------------
# کلاس والد: شکل هندسی
# ----------------------------------------------------------------------
class GeometricShape(ABC):
    """کلاس پایه برای همه‌ی اشکال هندسی."""

    def __init__(self, name: str, char: str = "*"):
        if len(char) != 1:
            raise ValueError("char bayad faghat yek karakter bashad")
        self.name = name      # نام شکل (فینگلیش)
        self.char = char      # کاراکتری که شکل با آن رسم می‌شود

    @staticmethod
    def _check_positive(**values):
        """اطمینان از مثبت بودن ابعاد."""
        for key, val in values.items():
            if val <= 0:
                raise ValueError(f"{key} bayad bozorgtar az sefr bashad")

    @abstractmethod
    def area(self) -> float:
        """محاسبه‌ی مساحت."""

    @abstractmethod
    def perimeter(self) -> float:
        """محاسبه‌ی محیط."""

    @abstractmethod
    def draw(self) -> str:
        """ساخت رشته‌ی متنی شکل با کاراکتر انتخابی."""

    def display(self) -> None:
        """نمایش شکل و مشخصات آن در کنسول."""
        print(f"\n=== {self.name} (Karakter: '{self.char}') ===")
        print(self.draw())
        print(f"Masahat : {self.area():.2f}")
        print(f"Mohit   : {self.perimeter():.2f}")

    def __str__(self) -> str:
        return (f"{self.name}(masahat={self.area():.2f}, "
                f"mohit={self.perimeter():.2f})")


# ----------------------------------------------------------------------
# مثلث (متساوی‌الساقین)
# ----------------------------------------------------------------------
class Triangle(GeometricShape):
    def __init__(self, base: float, height: int, char: str = "*"):
        super().__init__("Mosalas", char)
        self._check_positive(base=base, height=height)
        self.base = base
        self.height = int(height)

    def _side(self) -> float:
        """طول ساق مثلث متساوی‌الساقین."""
        return math.sqrt((self.base / 2) ** 2 + self.height ** 2)

    def area(self) -> float:
        return 0.5 * self.base * self.height

    def perimeter(self) -> float:
        return self.base + 2 * self._side()

    def draw(self) -> str:
        width = max(1, int(self.base))
        rows = []
        for i in range(self.height):
            if self.height == 1:
                n = width
            else:
                n = 1 + round((width - 1) * i / (self.height - 1))
            if (width - n) % 2:          # حفظ تقارن شکل
                n += 1
            rows.append((self.char * n).center(width).rstrip())
        return "\n".join(rows)


# ----------------------------------------------------------------------
# مربع
# ----------------------------------------------------------------------
class Square(GeometricShape):
    def __init__(self, side: int, char: str = "#"):
        super().__init__("Morabba", char)
        self._check_positive(side=side)
        self.side = int(side)

    def area(self) -> float:
        return self.side ** 2

    def perimeter(self) -> float:
        return 4 * self.side

    def draw(self) -> str:
        # فاصله بین کاراکترها برای شبیه‌تر شدن به مربع در کنسول
        row = " ".join(self.char * self.side)
        return "\n".join([row] * self.side)


# ----------------------------------------------------------------------
# مستطیل
# ----------------------------------------------------------------------
class Rectangle(GeometricShape):
    def __init__(self, width: int, height: int, char: str = "@"):
        super().__init__("Mostatil", char)
        self._check_positive(width=width, height=height)
        self.width = int(width)
        self.height = int(height)

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

    def draw(self) -> str:
        row = " ".join(self.char * self.width)
        return "\n".join([row] * self.height)


# ----------------------------------------------------------------------
# دایره
# ----------------------------------------------------------------------
class Circle(GeometricShape):
    def __init__(self, radius: int, char: str = "o"):
        super().__init__("Dayere", char)
        self._check_positive(radius=radius)
        self.radius = int(radius)

    def area(self) -> float:
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius

    def draw(self) -> str:
        r = self.radius
        rows = []
        for y in range(-r, r + 1):
            # محور افقی دو برابر می‌شود چون کاراکترها بلندتر از عرضشان هستند
            row = "".join(
                self.char if (x / 2) ** 2 + y ** 2 <= r ** 2 else " "
                for x in range(-2 * r, 2 * r + 1)
            )
            rows.append(row.rstrip())
        return "\n".join(rows)


# ----------------------------------------------------------------------
# بخش راهنما (Rahnama)
# ----------------------------------------------------------------------
HELP_STRUCTURE = """
--- Sakhtar-e barname (Ers-bari) ---

GeometricShape (Shekl-e Hendesi)   <- kelas-e valed
 |-- Triangle   (Mosalas)
 |-- Square     (Morabba)
 |-- Rectangle  (Mostatil)
 +-- Circle     (Dayere)           <- kelas-haye farzand

Kelas-e valed (GeometricShape) chizhaye moshtarak ra tarif mikonad:
  * attribute-ha : name (esm-e shekl) va char (karakter-e resm)
  * method-ha    : area()      -> mohasebe-ye masahat
                   perimeter() -> mohasebe-ye mohit
                   draw()      -> sakhtan-e shekl ba karakter
                   display()   -> namayesh dar console
Area, perimeter va draw "abstract" hastand; yani har kelas-e farzand
bayad an-ha ra be shekl-e khodash piyade-sazi konad.
"""

HELP_FORMULAS = """
--- Formul-ha va attribute-ha ---

Mosalas (Triangle)  [mosalas-e motasavi-al-saghein]
  attribute : base (ghaede), height (ertefa)
  Masahat   = 1/2 x ghaede x ertefa
  Zel       = sqrt((ghaede/2)^2 + ertefa^2)
  Mohit     = ghaede + 2 x zel

Morabba (Square)
  attribute : side (zel)
  Masahat   = zel x zel
  Mohit     = 4 x zel

Mostatil (Rectangle)
  attribute : width (arz), height (tool)
  Masahat   = arz x tool
  Mohit     = 2 x (arz + tool)

Dayere (Circle)
  attribute : radius (shoa)
  Masahat   = pi x shoa x shoa
  Mohit     = 2 x pi x shoa
"""

HELP_CONCEPTS = """
--- Mafahim-e shey-gera-ei (OOP) dar in barname ---

1) Ers-bari (Inheritance)
   Triangle, Square, Rectangle va Circle az GeometricShape ers mibarand:
       class Square(GeometricShape): ...

2) Chand-rikhti (Polymorphism)
   Hame-ye ashkal method-e display() daran, ama har kodam shekl-e
   khodash ra resm mikonad. Dar barname ba yek halghe rooye hame
   display() seda zade mishavad:
       for shape in shapes:
           shape.display()

3) Entezae-sazi (Abstraction)
   GeometricShape ba ABC va @abstractmethod sakhte shode; nemishavad
   mostaghim az an shey sakht. Faghat kelas-haye farzand ghabel-e
   sakht hastand.

4) Ghalaf-sazi (Encapsulation)
   Dorost budan-e ab'ad (mosbat budan) dar _check_positive() barresi
   mishavad ta shekl-e na-motabar sakhte nashavad.
"""

HELP_USAGE = """
--- Nahve-ye estefade az kelas-ha dar code-e khodetan ---

    from shapes import Triangle, Square, Rectangle, Circle

    t = Triangle(base=9, height=5, char="*")
    t.display()                      # resm + masahat + mohit

    s = Square(side=4, char="#")
    print(s.area())                  # faghat masahat -> 16
    print(s.perimeter())             # faghat mohit   -> 16
    print(s.draw())                  # faghat matn-e shekl

Baraye sakhtan-e shekl-e jadid:
    1) az GeometricShape ers bebarid
    2) area(), perimeter() va draw() ra piyade-sazi konid
"""

HELP_TOPICS = {
    "1": ("Sakhtar-e barname va kelas-ha", HELP_STRUCTURE),
    "2": ("Formul-ha va attribute-ha", HELP_FORMULAS),
    "3": ("Mafahim-e OOP", HELP_CONCEPTS),
    "4": ("Nahve-ye estefade dar code", HELP_USAGE),
}


def show_help() -> None:
    """منوی راهنما."""
    while True:
        print("\n===== Rahnama (Help) =====")
        for key, (title, _) in HELP_TOPICS.items():
            print(f"  {key}. {title}")
        print("  0. Bazgasht be menu-ye asli")
        choice = input("Entekhab: ").strip()
        if choice == "0":
            return
        if choice in HELP_TOPICS:
            print(HELP_TOPICS[choice][1])
            input("Baraye bazgasht Enter bezanid...")
        else:
            print("Khata: gozine-ye na-motabar.")


# ----------------------------------------------------------------------
# ورودی گرفتن از کاربر
# ----------------------------------------------------------------------
def read_int(prompt: str) -> int:
    """خواندن یک عدد صحیح مثبت."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("Khata: lotfan yek adad-e sahih va mosbat vared konid.")


def read_char(default: str) -> str:
    """خواندن کاراکتر رسم (Enter = پیش‌فرض)."""
    text = input(f"Karakter-e resm (Enter = '{default}'): ").strip()
    return text[0] if text else default


# ----------------------------------------------------------------------
# منوی اصلی
# ----------------------------------------------------------------------
def draw_triangle() -> None:
    base = read_int("Ghaede (base): ")
    height = read_int("Ertefa (height): ")
    Triangle(base, height, read_char("*")).display()


def draw_square() -> None:
    side = read_int("Tool-e zel (side): ")
    Square(side, read_char("#")).display()


def draw_rectangle() -> None:
    width = read_int("Arz (width): ")
    height = read_int("Tool (height): ")
    Rectangle(width, height, read_char("@")).display()


def draw_circle() -> None:
    radius = read_int("Shoa (radius): ")
    Circle(radius, read_char("o")).display()


def demo() -> None:
    """نمایش همه‌ی اشکال با هم (چندریختی)."""
    shapes = [
        Triangle(base=9, height=5, char="*"),
        Square(side=5, char="#"),
        Rectangle(width=8, height=3, char="@"),
        Circle(radius=4, char="o"),
    ]
    for shape in shapes:
        shape.display()
    total = sum(s.area() for s in shapes)
    print(f"\nMajmoo-e masahat-e hame-ye ashkal: {total:.2f}")


MENU_ACTIONS = {
    "1": draw_triangle,
    "2": draw_square,
    "3": draw_rectangle,
    "4": draw_circle,
    "5": demo,
    "6": show_help,
}


def main() -> None:
    while True:
        print("\n========== Resm-e Ashkal-e Hendesi ==========")
        print("  1. Mosalas   (Triangle)")
        print("  2. Morabba   (Square)")
        print("  3. Mostatil  (Rectangle)")
        print("  4. Dayere    (Circle)")
        print("  5. Namayesh-e hame-ye ashkal")
        print("  6. Rahnama / Amoozesh (Help)")
        print("  0. Khorooj")
        choice = input("Entekhab: ").strip()
        if choice == "0":
            print("Khodahafez!")
            break
        action = MENU_ACTIONS.get(choice)
        if action:
            action()
        else:
            print("Khata: gozine-ye na-motabar. Adad-e 0 ta 6 ra vared konid.")


if __name__ == "__main__":
    main()
