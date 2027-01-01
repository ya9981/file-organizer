# File Organizer | منظم الملفات

[English](#english) | [العربية](#العربية)

---

<a name="english"></a>

## English

A dark-mode desktop GUI built with **CustomTkinter** to sort top-level files in a folder into category subfolders safely, with dry-run preview and single-operation undo.

### Features

- Categorizes top-level files into `Images`, `Videos`, `Audio`, `Documents`, `Archives`, `Programs`, `Code`, or `Others` (subfolders are not traversed).
- Preview mode (**Dry Run**) enabled by default.
- Automatic filename conflict resolution (`_1`, `_2`, ...).
- **Undo Last Operation** to restore moved files before starting another run or closing the app.

### Installation & Usage

#### Option 1: Windows Executable (Recommended)
Download `organizer.exe` from the [Releases](https://github.com/ya9981/file-organizer/releases) page and run it directly without installing Python.

#### Option 2: Run from Source (Python)
```bash
git clone https://github.com/ya9981/file-organizer.git
cd file-organizer
pip install -r requirements.txt
python organizer.py
```

---

<a name="العربية"></a>

## العربية

واجهة سطح مكتب داكنة مبنية باستخدام **CustomTkinter** لفرز الملفات الموجودة في المستوى الأعلى لأي مجلد إلى مجلدات فرعية مصنفة بأمان، مع ميزة المعاينة قبل التنفيذ (**Dry Run**) والتراجع عن آخر عملية.

### المميزات

- تصنيف الملفات في المستوى الأعلى إلى: `Images`، `Videos`، `Audio`، `Documents`، `Archives`، `Programs`، `Code`، أو `Others` (لا يتم فحص المجلدات الفرعية).
- تفعيل وضع المعاينة (**Dry Run**) افتراضياً.
- حل تعارض أسماء الملفات تلقائياً بإضافة لاحقة (`_1`، `_2`، ...).
- زر **Undo Last Operation** لإعادة الملفات المنقولة قبل بدء عملية جديدة أو إغلاق البرنامج.

### التثبيت والاستخدام

#### الخيار 1: ملف تنفيذي لنظام Windows (موصى به)
حمّل `organizer.exe` من صفحة [الإصدارات (Releases)](https://github.com/ya9981/file-organizer/releases) وشغّله مباشرة دون الحاجة لتثبيت Python.

#### الخيار 2: التشغيل من الكود المصدري (Python)
```bash
git clone https://github.com/ya9981/file-organizer.git
cd file-organizer
pip install -r requirements.txt
python organizer.py
```
