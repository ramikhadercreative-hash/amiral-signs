// مصفوفة تحتوي على بيانات الإشارات (الثوابت المتغيرة)
const signsData = [
    { id: 1, image: "test1.jpg", alt: "إشارة 1" },
    { id: 2, image: "test1.jpg", alt: "إشارة 2" },
    { id: 3, image: "test1.jpg", alt: "إشارة 3" },
    { id: 4, image: "test1.jpg", alt: "إشارة 4" },
    { id: 5, image: "test1.jpg", alt: "إشارة 5" },
    { id: 6, image: "test1.jpg", alt: "إشارة 6" },
    { id: 7, image: "test1.jpg", alt: "إشارة 7" },
    { id: 8, image: "test1.jpg", alt: "إشارة 8" },
    { id: 9, image: "test1.jpg", alt: "إشارة 9" },
    { id: 10, image: "test1.jpg", alt: "إشارة 10" },
    { id: 11, image: "test1.jpg", alt: "إشارة 11" },
    { id: 12, image: "test1.jpg", alt: "إشارة 12" },
    { id: 13, image: "test1.jpg", alt: "إشارة 13" },
    { id: 14, image: "test1.jpg", alt: "إشارة 14" },
    { id: 15, image: "test1.jpg", alt: "إشارة 15" },
    { id: 16, image: "test1.jpg", alt: "إشارة 16" }
];

// استهداف حاوية الشبكة في HTML
const gridContainer = document.getElementById('signs-grid');

// دالة لإنشاء العناصر وعرضها في الصفحة
function renderSigns() {
    // تفريغ الحاوية قبل الإضافة
    gridContainer.innerHTML = '';

    // المرور على كل عنصر في المصفوفة
    signsData.forEach(sign => {
        // إنشاء المربع (div) الذي يحوي الصورة
        const box = document.createElement('div');
        box.className = 'sign-box';

        // إنشاء عنصر الصورة (img)
        const images = [
            "assets/1.jpg", 
            "assets/2.jpg",
            "assets/4.jpg",
            "assets/5.jpg",
            "assets/6.jpg",
            "assets/7.jpg",
            "assets/8.jpg",
            "assets/9.jpg",
            "assets/10.jpg",
            "assets/11.jpg",
            
        ];

        // إضافة الصورة داخل المربع، والمربع داخل الشبكة
        box.appendChild(img);
        gridContainer.appendChild(box);
    });
}

// تنفيذ الدالة عند اكتمال تحميل الصفحة
document.addEventListener('DOMContentLoaded', renderSigns);