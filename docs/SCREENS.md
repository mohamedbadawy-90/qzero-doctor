# خريطة الشاشات (32 شاشة)

مولّدة تلقائياً من الصفحات (`python3 tools/docs.py`). العمود الأخير: الشاشات اللي تفتح من هذه الشاشة.


## الدخول

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 1 | دخول الدكتور | `screens/start/signin.html` | Doctor sign in | `dotp` |
| 2 | كود التحقق | `screens/start/otp.html` | Verification code | `signin`، `bio` |
| 3 | البصمة | `screens/start/biometric.html` | Biometric unlock | `today` |

## اليوم

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 4 | اليوم | `screens/today/list.html` | Today | `dnotifs`، `pfile`، `late`، `noaccess`، `sched`، `msgs`، `acct` |
| 5 | ملف المريض | `screens/today/patient.html` | Patient file | `today`، `consent` |
| 6 | ملف المريض | `screens/today/no-access.html` | Patient file | `today`، `pfile`، `declined` |

## الزيارة

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 7 | موافقة التسجيل | `screens/visit/consent.html` | Recording consent | `pfile`، `rec`، `declined` |
| 8 | المريض رفض التسجيل | `screens/visit/declined.html` | Patient declined recording | `consent`، `rx` |
| 9 | التسجيل | `screens/visit/recording.html` | Recording | `consent`، `drafting` |
| 10 | التسجيل بدون إنترنت | `screens/visit/recording-offline.html` | Recording offline | `consent`، `drafting` |
| 11 | المسودة | `screens/visit/drafting.html` | Drafting | `review` |
| 12 | مراجعة الملاحظة | `screens/visit/review.html` | Review the note | `rec`، `rx` |
| 13 | مصدر الجملة | `screens/visit/review-source.html` | Sentence source | `rec`، `review` |
| 14 | الروشتة | `screens/visit/prescription.html` | Prescription | `review`، `allergy`، `sent` |
| 15 | تنبيه حساسية | `screens/visit/allergy-alert.html` | Allergy alert | `rx`، `sent` |
| 16 | اتبعتت | `screens/visit/sent.html` | Sent | `a4`، `today` |
| 17 | معاينة الروشتة المطبوعة | `screens/visit/print-a4.html` | Printed prescription preview | `sent` |

## جدولي

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 18 | جدولي | `screens/schedule/day.html` | My schedule | `block`، `slots`، `late`، `today`، `msgs`، `acct` |
| 19 | حجب وقت | `screens/schedule/block-time.html` | Block time | `sched` |
| 20 | أنا متأخر | `screens/schedule/running-late.html` | Running late | `sched` |
| 21 | إضافة مواعيد | `screens/schedule/add-slots.html` | Add slots | `sched` |

## الرسايل

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 22 | الرسايل | `screens/messages/list.html` | Messages | `thread`، `today`، `sched`، `acct` |
| 23 | محادثة | `screens/messages/thread.html` | Conversation | `msgs` |

## حسابي

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 24 | حسابي | `screens/account/home.html` | My account | `sig`، `appearance`، `dnotifs`، `usage`، `signin`، `today`، `sched`، `msgs` |
| 25 | الثيم والمظهر | `screens/account/appearance.html` | Theme and appearance | `acct` |
| 26 | التوقيع والختم | `screens/account/signature.html` | Signature and stamp | `acct` |
| 27 | الإشعارات | `screens/account/notifications.html` | Notifications | `acct` |
| 28 | استهلاك الكاتب الطبي | `screens/account/ai-usage.html` | AI scribe usage | `acct` |

## الحالات

| # | الشاشة | الملف | EN | يودّي إلى |
|---|---|---|---|---|
| 29 | مفيش مرضى | `screens/states/empty.html` | No patients | `sched` |
| 30 | بدون إنترنت | `screens/states/offline.html` | Offline | `today` |
| 31 | حصلت مشكلة | `screens/states/error.html` | Something went wrong | `today` |
| 32 | بيحمّل | `screens/states/loading.html` | Loading | - |
