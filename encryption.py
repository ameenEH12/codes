import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from cryptography.fernet import Fernet
import random
import string

class CipherApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        # إعدادات النافذة الرئيسية
        self.setWindowTitle('Green hat EH12')
        self.setGeometry(300, 200, 900, 100)
        
        # تطبيق سمة ألوان
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2b2b2b;
            }
            QLabel {
                color: #ffffff;
                font-size: 14px;
                font-weight: bold;
            }
            QTextEdit, QComboBox, QLineEdit {
                background-color: #3c3c3c;
                color: #ffffff;
                border: 1px solid #555555;
                border-radius: 5px;
                padding: 8px;
                font-size: 19px;
                selection-background-color: #4CAF50;
            }
            QComboBox::drop-down {
                border: none;
                background-color: #4CAF50;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid white;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 12px 24px;
                font-size: 16px;
                font-weight: bold;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
                transform: translateY(-1px);
            }
            QPushButton:pressed {
                background-color: #3d8b40;
                transform: translateY(1px);
            }
            QPushButton#decryptBtn {
                background-color: #2196F3;
            }
            QPushButton#decryptBtn:hover {
                background-color: #0b7dda;
            }
            QPushButton#clearBtn {
                background-color: #f44336;
            }
            QPushButton#clearBtn:hover {
                background-color: #da190b;
            }
            QPushButton#infoBtn {
                background-color: #FF9800;
            }
            QPushButton#infoBtn:hover {
                background-color: #e68900;
            }
            QGroupBox {
                color: #4CAF50;
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #4CAF50;
                border-radius: 10px;
                margin-top: 10px;
                padding-top: 15px;
                background-color: rgba(0, 0, 0, 0.3);
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 10px 0 10px;
            }
        """)
        
        # إنشاء الويدجيت المركزي
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # التخطيط الرئيسي
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # عنوان التطبيق
        title_label = QLabel('🔐 نظام تشفير EH12 🔐')
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                color: #4CAF50;
                font-size: 32px;
                font-weight: bold;
                padding: 15px;
                background-color: rgba(76, 175, 80, 0.1);
                border-radius: 10px;
                border: 2px solid #4CAF50;
            }
        """)
        main_layout.addWidget(title_label)
        
        # مجموعة خيارات التشفير
        cipher_group = QGroupBox("اختر خوارزمية التشفير")
        cipher_layout = QHBoxLayout()
        
        # القائمة المنسدلة لاختيار نوع التشفير
        self.cipher_combo = QComboBox()
        self.cipher_combo.addItems([
            "Caesar Cipher",
            "XOR Cipher",
            "Fernet (AES)"
        ])
        self.cipher_combo.setCurrentIndex(0)
        cipher_layout.addWidget(self.cipher_combo)
        
# زر لعرض معلومات عن التشفير المختار
        self.info_btn = QPushButton("🔍 معلومات عن التشفير")
        self.info_btn.setObjectName("infoBtn")
        self.info_btn.clicked.connect(self.show_cipher_info)
        cipher_layout.addWidget(self.info_btn)
        
        cipher_group.setLayout(cipher_layout)
        main_layout.addWidget(cipher_group)
        
        # قسم النص الأصلي
        original_group = QGroupBox("📝 النص الأصلي")
        original_layout = QVBoxLayout()
        
        self.original_text = QTextEdit()
        self.original_text.setPlaceholderText("أدخل النص الذي تريد تشفيره هنا...")
        self.original_text.setMinimumHeight(150)
        self.original_text.textChanged.connect(self.update_char_count)
        original_layout.addWidget(self.original_text)
        
        # عداد الأحرف للنص الأصلي
        self.original_char_count = QLabel("عدد الأحرف: 0")
        self.original_char_count.setStyleSheet("color: #888888; font-size: 12px;")
        original_layout.addWidget(self.original_char_count)
        
        original_group.setLayout(original_layout)
        main_layout.addWidget(original_group)
        
        # قسم أزرار التحكم
        button_layout = QHBoxLayout()
        
        self.encrypt_btn = QPushButton("🔒 تشفير النص")
        self.encrypt_btn.clicked.connect(self.encrypt_text)
        button_layout.addWidget(self.encrypt_btn)
        
        self.decrypt_btn = QPushButton("🔓 فك التشفير")
        self.decrypt_btn.setObjectName("decryptBtn")
        self.decrypt_btn.clicked.connect(self.decrypt_text)
        button_layout.addWidget(self.decrypt_btn)
        
        self.clear_btn = QPushButton("🗑️ مسح الكل")
        self.clear_btn.setObjectName("clearBtn")
        self.clear_btn.clicked.connect(self.clear_all)
        button_layout.addWidget(self.clear_btn)
        
        main_layout.addLayout(button_layout)
        
        # قسم النص المشفر
        encrypted_group = QGroupBox("📄 النص المشفر / فك التشفير")
        encrypted_layout = QVBoxLayout()
        
        self.encrypted_text = QTextEdit()
        self.encrypted_text.setPlaceholderText("النص المشفر سيظهر هنا...")
        self.encrypted_text.setMinimumHeight(150)
        self.encrypted_text.textChanged.connect(self.update_encrypted_char_count)
        encrypted_layout.addWidget(self.encrypted_text)
        
        # عداد الأحرف للنص المشفر
        self.encrypted_char_count = QLabel("عدد الأحرف: 0")
        self.encrypted_char_count.setStyleSheet("color: #888888; font-size: 12px;")
        encrypted_layout.addWidget(self.encrypted_char_count)
        
        encrypted_group.setLayout(encrypted_layout)
        main_layout.addWidget(encrypted_group)
        
        # قسم مفتاح التشفير
        key_group = QGroupBox("🔑 مفتاح التشفير")
        key_layout = QHBoxLayout()
        
        self.key_input = QLineEdit()
        self.key_input.setPlaceholderText("أدخل مفتاح التشفير (رقم لـ Caesar، نص لـ XOR)")
        key_layout.addWidget(self.key_input)
        
        self.generate_key_btn = QPushButton("🎲 إنشاء مفتاح عشوائي")
        self.generate_key_btn.clicked.connect(self.generate_random_key)
        key_layout.addWidget(self.generate_key_btn)
        
        key_group.setLayout(key_layout)
        main_layout.addWidget(key_group)
        
        # قسم المعلومات الإحصائية
        stats_group = QGroupBox("📊 معلومات التشفير")
        stats_layout = QGridLayout()
        
        self.cipher_label = QLabel("الخوارزمية: Caesar Cipher")
        self.key_label = QLabel("المفتاح المستخدم: لا يوجد")
        self.status_label = QLabel("الحالة: جاهز")
        
        stats_layout.addWidget(self.cipher_label, 0, 0)
        stats_layout.addWidget(self.key_label, 0, 1)
        stats_layout.addWidget(self.status_label, 1, 0, 1, 2)
        
        stats_group.setLayout(stats_layout)
        main_layout.addWidget(stats_group)
        
        # قسم معلومات التطبيق
        info_label = QLabel('تم التطوير بواسطة نظام التشفير المتقدم - جميع خوارزميات التشفير لأغراض تعليمية')
        info_label.setAlignment(Qt.AlignCenter)
        info_label.setStyleSheet("""
            QLabel {
                color: #888888;
                font-size: 12px;
                padding: 10px;
                border-top: 1px solid #555555;
                margin-top: 10px;
            }
        """)
        main_layout.addWidget(info_label)
        
        # تهيئة مفتاح Fernet
        self.fernet_key = Fernet.generate_key()
        self.fernet_cipher = Fernet(self.fernet_key)
        
        # تحديث المعلومات الإحصائية
        self.cipher_combo.currentTextChanged.connect(self.update_stats)
        self.key_input.textChanged.connect(self.update_stats)
        
    def update_char_count(self):
        text = self.original_text.toPlainText()
        self.original_char_count.setText(f"عدد الأحرف: {len(text)}")
        
    def update_encrypted_char_count(self):
        text = self.encrypted_text.toPlainText()
        self.encrypted_char_count.setText(f"عدد الأحرف: {len(text)}")
        
    def update_stats(self):
        cipher_type = self.cipher_combo.currentText()
        key = self.key_input.text()
        
        self.cipher_label.setText(f"الخوارزمية: {cipher_type}")
        if key:
            self.key_label.setText(f"المفتاح المستخدم: {key}")
        else:
            self.key_label.setText("المفتاح المستخدم: لا يوجد")
    
    def show_cipher_info(self):
        cipher_type = self.cipher_combo.currentText()
        
        cipher_info = {
            "Caesar Cipher": """
            <h3>تشفير قيصر (Caesar Cipher)</h3>
            <p><b>الوصف:</b> أحد أقدم طرق التشفير، سمي على اسم يوليوس قيصر الذي استخدمه في مراسلاته العسكرية.</p>
            <p><b>طريقة العمل:</b> يقوم بإزاحة كل حرف في النص بعدد محدد من المواضع في الأبجدية.</p>
            <p><b>مثال:</b> مع إزاحة 3، يصبح A → D، B → E، وهكذا.</p>
            <p><b>الأمان:</b> ضعيف جداً وسهل الاختراق بالهجوم الشامل.</p>
            <p><b>المفتاح:</b> رقم من 1 إلى 25 يمثل عدد مرات الإزاحة.</p>
            """,
            
            "XOR Cipher": """
            <h3>تشفير XOR</h3>
            <p><b>الوصف:</b> طريقة تشفير تعتمد على العملية المنطقية XOR (أو الحصري).</p>
            <p><b>طريقة العمل:</b> يتم تطبيق عملية XOR بين كل حرف في النص والمفتاح.</p>
            <p><b>مثال:</b> إذا كان الحرف 'A' (65) والمفتاح 'S' (83)، تكون النتيجة 65 XOR 83 = 18.</p>
            <p><b>الأمان:</b> متوسط، ولكن يمكن اختراقه إذا كان المفتاح قصيراً أو متكرراً.</p>
            <p><b>المفتاح:</b> سلسلة نصية بأي طول.</p>
            """,
            
            "Fernet (AES)": """
            <h3>تشفير Fernet (AES)</h3>
            <p><b>الوصف:</b> طريقة تشفير قوية وآمنة تعتمد على خوارزمية AES المتقدمة.</p>
            <p><b>طريقة العمل:</b> يستخدم تشفيراً متماثلاً بمفتاح 128 بت مع مصادقة الرسائل.</p>
            <p><b>مثال:</b> يستخدم عادة في تطبيقات الأمان الحقيقية.</p>
            <p><b>الأمان:</b> عالي جداً ومقاوم للهجمات المعروفة.</p>
            <p><b>المفتاح:</b> يتم توليده تلقائياً وهو فريد لكل جلسة.</p>
            """
        }
        
        info_dialog = QDialog(self)
        info_dialog.setWindowTitle(f"معلومات عن {cipher_type}")
        info_dialog.setGeometry(400, 300, 500, 400)
        info_dialog.setStyleSheet("""
            QDialog {
                background-color: #2b2b2b;
            }
            QTextBrowser {
                background-color: #3c3c3c;
                color: #ffffff;
                border: 1px solid #555555;
                border-radius: 5px;
                padding: 15px;
                font-size: 14px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        
        layout = QVBoxLayout(info_dialog)
        
        text_browser = QTextBrowser()
        text_browser.setHtml(cipher_info[cipher_type])
        text_browser.setOpenExternalLinks(True)
        layout.addWidget(text_browser)
        
        close_btn = QPushButton("إغلاق")
        close_btn.clicked.connect(info_dialog.close)
        layout.addWidget(close_btn, alignment=Qt.AlignCenter)
        
        info_dialog.exec_()
    
    def encrypt_text(self):
        text = self.original_text.toPlainText().strip()
        if not text:
            QMessageBox.warning(self, "تحذير", "الرجاء إدخال نص للتشفير")
            return
        
        cipher_type = self.cipher_combo.currentText()
        key = self.key_input.text().strip()
        
        try:
            self.status_label.setText("الحالة: جارِ التشفير...")
            
            if cipher_type == "Caesar Cipher":
                shift = 3 if not key or not key.isdigit() else (int(key) % 26)
                if shift == 0:
                    shift = 3
                encrypted = self.caesar_cipher(text, shift)
                
            elif cipher_type == "XOR Cipher":
                xor_key = key if key else "secret"
                encrypted = self.xor_cipher(text, xor_key, encrypt=True)
                
            elif cipher_type == "Fernet (AES)":
                encrypted = self.fernet_cipher.encrypt(text.encode()).decode()
            else:
                encrypted = "خوارزمية غير معروفة"
            
            self.encrypted_text.setPlainText(encrypted)
            self.status_label.setText("الحالة: تم التشفير بنجاح ✓")
            
        except Exception as e:
            self.status_label.setText("الحالة: فشل التشفير ✗")
            QMessageBox.critical(self, "خطأ", f"حدث خطأ أثناء التشفير: {str(e)}")
    
    def decrypt_text(self):
        text = self.encrypted_text.toPlainText().strip()
        if not text:
            QMessageBox.warning(self, "تحذير", "الرجاء إدخال نص لفك التشفير")
            return
        
        cipher_type = self.cipher_combo.currentText()
        key = self.key_input.text().strip()
        
        try:
            self.status_label.setText("الحالة: جارِ فك التشفير...")
            
            if cipher_type == "Caesar Cipher":
                shift = 3 if not key or not key.isdigit() else (int(key) % 26)
                if shift == 0:
                    shift = 3
                decrypted = self.caesar_cipher(text, -shift)
                
            elif cipher_type == "XOR Cipher":
                xor_key = key if key else "secret"
                decrypted = self.xor_cipher(text, xor_key, encrypt=False)
                
            elif cipher_type == "Fernet (AES)":
                decrypted = self.fernet_cipher.decrypt(text.encode()).decode()
            else:
                decrypted = "خوارزمية غير معروفة"
            
            self.original_text.setPlainText(decrypted)
            self.status_label.setText("الحالة: تم فك التشفير بنجاح ✓")
            
        except Exception as e:
            self.status_label.setText("الحالة: فشل فك التشفير ✗")
            QMessageBox.critical(self, "خطأ", f"حدث خطأ أثناء فك التشفير: {str(e)}\n\nتأكد من:\n1. استخدام نفس خوارزمية التشفير\n2. استخدام المفتاح الصحيح\n3. أن النص المشفر سليم")
    
    def caesar_cipher(self, text, shift):
        """تصحيح كامل لتشفير قيصر للغتين العربية والإنجليزية"""
        result = []
        
        for char in text:
            # الإنجليزية الصغيرة
            if 'a' <= char <= 'z':
                base = ord('a')
                new_char = chr((ord(char) - base + shift) % 26 + base)
                result.append(new_char)
            
            # الإنجليزية الكبيرة
            elif 'A' <= char <= 'Z':
                base = ord('A')
                new_char = chr((ord(char) - base + shift) % 26 + base)
                result.append(new_char)
            
            # العربية (من أ إلى ي)
            elif '\u0627' <= char <= '\u064A':
                # الخريطة العربية الكاملة
                arabic_letters = [
                    'ا', 'ب', 'ت', 'ث', 'ج', 'ح', 'خ', 'د', 'ذ', 'ر', 'ز',
                    'س', 'ش', 'ص', 'ض', 'ط', 'ظ', 'ع', 'غ', 'ف', 'ق', 'ك',
                    'ل', 'م', 'ن', 'ه', 'و', 'ي'
                ]
                
                # البحث عن الحرف في القائمة
                if char in arabic_letters:
                    index = arabic_letters.index(char)
                    new_index = (index + shift) % len(arabic_letters)
                    result.append(arabic_letters[new_index])
                else:
                    result.append(char)
            
            # الحفاظ على باقي الأحرف كما هي
            else:
                result.append(char)
        
        return ''.join(result)
    
    def xor_cipher(self, text, key, encrypt=True):
        """تشفير XOR محسّن"""
        result = []
        key_len = len(key)
        
        for i, char in enumerate(text):
            key_char = key[i % key_len]
            
            # تطبيق XOR
            xor_result = ord(char) ^ ord(key_char)
            
            # للعرض بشكل مقروء، نحول إلى نص إذا كان حرفاً مطبوعاً
            if 32 <= xor_result <= 126:
                result.append(chr(xor_result))
            else:
                # نستخدم الترميز السداسي عشر للأحرف غير المطبوعة
                result.append(f"\\x{xor_result:02x}")
        
        return ''.join(result)
    
    def generate_random_key(self):
        cipher_type = self.cipher_combo.currentText()
        
        if cipher_type == "Caesar Cipher":
            random_key = str(random.randint(1, 25))
            self.key_input.setText(random_key)
            
        elif cipher_type == "XOR Cipher":
            # إنشاء مفتاح عشوائي بطول 8-16 حرف
            length = random.randint(8, 16)
            random_key = ''.join(random.choices(
                string.ascii_letters + string.digits + "!@#$%^&*()", 
                k=length
            ))
            self.key_input.setText(random_key)
            
        elif cipher_type == "Fernet (AES)":
            QMessageBox.information(self, "معلومات", 
                "تشفير Fernet يستخدم مفتاحاً آلياً داخلياً.\n" +
                "يتم توليد مفتاح جديد تلقائياً عند تشغيل البرنامج.")
    
    def clear_all(self):
        self.original_text.clear()
        self.encrypted_text.clear()
        self.key_input.clear()
        self.status_label.setText("الحالة: جاهز")
        self.original_char_count.setText("عدد الأحرف: 0")
        self.encrypted_char_count.setText("عدد الأحرف: 0")

def main():
    app = QApplication(sys.argv)
    
    # تعيين الخط للدعم العربي بشكل أفضل
    font = QFont("Arial", 11)
    app.setFont(font)
    
    # دعم اللغة العربية
    app.setLayoutDirection(Qt.RightToLeft)
    
    # إنشاء وتشغيل النافذة
    window = CipherApp()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()

