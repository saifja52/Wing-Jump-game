# 🐦 Wing Jump

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green.svg?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)

**[العربية](#-العربية) | [English](#-english)**

---

## 🇸🇦 العربية

**Wing Jump** هي لعبة أركيد ثنائية الأبعاد (2D) ممتعة وسريعة الإيقاع مستوحاة من ألعاب الطيران الكلاسيكية، تم تطويرها باستخدام لغة **Python** ومكتبة **Pygame**. تحكم بالطائر، وتجنب الأنابيب والأرض، وحاول تحقيق أعلى نتيجة ممكنة!

### ✨ مميزات اللعبة

- **نظام الأرواح (Lives System):** تبدأ اللعبة بـ **3 أرواح**؛ عند الاصطدام بأنبوب يتم خصم روح واحدة وإزالة الأنبوب الذي اصطدمت به لتكمل اللعب من نفس مكانك.
- **نظام المستويات (Leveling System):** يرتفع المستوى (`Level`) تلقائياً كلما جمعت **5 نقاط** جديدة.
- **مؤقت مباشر (Live Timer):** يحسب وقت بقائك على قيد الحياة بالثواني منذ لحظة بدء اللعب.
- **أنيميشن وفيزياء واقعية:** حركة أجنحة متغيرة للطائر، وجاذبية سلسة، وزاوية دوران ديناميكية تتغير مع صعود الطائر وهبوطه.
- **موسيقى خلفية:** تشغيل مستمر لموسيقى الخلفية طوال مدة اللعب.
- **إعادة تشغيل سريعة:** إمكانية إعادة اللعبة فوراً من شاشة النهاية دون الحاجة لإغلاق النافذة.

### 🎮 طريقة اللعب والتحكم

| المفتاح | الوظيفة |
| :---: | :--- |
| `SPACE` | بدء اللعبة من القائمة الرئيسية / القفز (الرفرفة للأعلى) أثناء اللعب |
| `R` | إعادة تشغيل اللعبة بعد انتهاء الأرواح (شاشة Game Over) |
| `X` (زر إغلاق النافذة) | الخروج من اللعبة |

### 📂 هيكل الملفات المطلوب (Project Structure)

لكي تعمل اللعبة بدون أي أخطاء في تحميل الصور أو الصوت، يجب أن تكون الملفات مرتبة بنفس الهيكل التالي بالضبط داخل مجلد المشروع:

```text
Wing-Jump/
│
├── Game code.py            # الملف الرئيسي لتشغيل اللعبة
├── README.md               # ملف الشرح والتوثيق
└── assets/                 # مجلد الملفات المساعدة (يجب إنشاؤه بنفس الاسم)
    ├── background.mp3      # موسيقى الخلفية
    ├── icon.png            # أيقونة نافذة اللعبة
    ├── background.png      # صورة الخلفية
    ├── ground.png          # صورة الأرضية المتحركة
    ├── bird_down.png       # حركة الطائر (الأجنحة للأسفل)
    ├── bird_mid.png        # حركة الطائر (الأجنحة في المنتصف)
    ├── bird_up.png         # حركة الطائر (الأجنحة للأعلى)
    ├── pipe_top.png        # الأنبوب العلوي
    ├── pipe_bottom.png     # الأنبوب السفلي
    ├── start.png           # صورة شاشة البداية
    └── game_over.png       # صورة شاشة نهاية اللعبة
```

> **ملاحظة مهمة:** تأكد من تطابق أسماء الملفات وامتداداتها (`.png` للصور و `.mp3` للصوت) داخل مجلد `assets/` كما هي مكتوبة أعلاه، لأن الكود يقرأها مباشرة من هذا المسار.

### 🛠️ المتطلبات والتثبيت والتشغيل

#### 1. المتطلبات الأساسية
- تثبيت لغة **Python** (يفضل إصدار 3.8 أو أحدث).
- تثبيت مكتبة **Pygame**.

#### 2. خطوات التشغيل عبر الطرفية (Terminal / CMD)

**الخطوة الأولى: تحميل المشروع (Clone)**
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```
*(استبدل الرابط برابط مستودعك على GitHub، أو يمكنك تحميل الملفات كـ ZIP وفك الضغط عنها)*

**الخطوة الثانية: تثبيت مكتبة Pygame**
```bash
pip install pygame
```

**الخطوة الثالثة: تشغيل اللعبة**
```bash
python "Game code.py"
```
*(على بعض الأنظمة قد تحتاج لاستخدام `python3 "Game code.py"`)*

### 👥 فريق العمل (الطلاب)

تم تصميم اللعبة وإعدادها وبرمجتها من قبل:

1. **سيف الدين خالد عيسى الجواسره** (`183389`)
2. **باسل عدنان محمد مياس** (`182592`)
3. **تالا سليمان علي بني خالد** (`181765`)

### 🔧 إعدادات سريعة في الكود (للتخصيص)

إذا أردت تعديل صعوبة اللعبة، يمكنك تغيير القيم التالية مباشرة من ملف `Game code.py`:
- `win_width`, `win_height`: أبعاد نافذة اللعبة (الافتراضي: `551 × 720`).
- `scroll_speed`: سرعة حركة الأرض والأنابيب (الافتراضي: `1`).
- `lives`: عدد الأرواح عند بدء اللعبة (الافتراضي: `3`).
- `clock.tick(60)`: معدل الإطارات في الثانية (الافتراضي: `60 FPS`).

---

## 🇬🇧 English

**Wing Jump** is a fun, fast-paced 2D arcade game inspired by classic flying games, built with **Python** and **Pygame**. Take control of the bird, dodge the pipes and the ground, and push for the highest score!

### ✨ Features

- **Lives System:** Start with **3 lives**. Hitting a pipe deducts one life and removes that pipe so you can keep playing from the same spot.
- **Leveling System:** Your `Level` automatically increases every time you score **5 points**.
- **Live Timer:** Tracks how many seconds you survive from the moment gameplay starts.
- **Smooth Animation & Physics:** Animated wing-flapping sprites, smooth gravity, and dynamic rotation angles that respond to the bird's upward and downward velocity.
- **Background Music:** Continuous looping background music throughout the game.
- **Quick Restart:** Restart immediately from the Game Over screen without closing the window.

### 🎮 Controls & Gameplay

| Key | Action |
| :---: | :--- |
| `SPACE` | Start the game from the main menu / Flap upward during gameplay |
| `R` | Restart the game after running out of lives (Game Over screen) |
| `X` (Window Close Button) | Exit the game |

### 📂 Project Structure

To ensure the game runs without missing image or audio errors, organize your project folder exactly like this:

```text
Wing-Jump/
│
├── Game code.py            # Main script to run the game
├── README.md               # Project documentation
└── assets/                 # Assets folder (must use this exact name)
    ├── background.mp3      # Background music
    ├── icon.png            # Game window icon
    ├── background.png      # Background skyline image
    ├── ground.png          # Scrolling ground image
    ├── bird_down.png       # Bird sprite (wings down)
    ├── bird_mid.png        # Bird sprite (wings middle)
    ├── bird_up.png         # Bird sprite (wings up)
    ├── pipe_top.png        # Top pipe obstacle
    ├── pipe_bottom.png     # Bottom pipe obstacle
    ├── start.png           # Start menu image
    └── game_over.png       # Game over screen image
```

> **Important:** Make sure every filename and extension (`.png` for images, `.mp3` for audio) inside the `assets/` folder matches the list above exactly, as the code loads them directly from these paths.

### 🛠️ Requirements, Installation & Running

#### 1. Prerequisites
- **Python** (version 3.8 or higher recommended)
- **Pygame** library

#### 2. How to Run via Terminal / CMD

**Step 1: Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```
*(Replace the URL with your GitHub repository link, or download and extract the ZIP file.)*

**Step 2: Install Pygame**
```bash
pip install pygame
```

**Step 3: Launch the game**
```bash
python "Game code.py"
```
*(On some systems, you may need to run `python3 "Game code.py"`.)*

### 👥 Development Team

Designed, prepared, and programmed by:

1. **Saif Al-Deen Khaled Issa Al-Jawasreh** (`183389`)
2. **Basel Adnan Mohammed Mayyas** (`182592`)
3. **Tala Suleiman Ali Bani Khaled** (`181765`)

### 🔧 Quick Customization

To tweak the game's difficulty or display settings, edit these values directly in `Game code.py`:
- `win_width`, `win_height`: Game window dimensions (default: `551 × 720`).
- `scroll_speed`: Scrolling speed for the pipes and ground (default: `1`).
- `lives`: Starting number of lives (default: `3`).
- `clock.tick(60)`: Target frame rate (default: `60 FPS`).