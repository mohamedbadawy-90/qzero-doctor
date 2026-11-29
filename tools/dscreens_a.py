"""Doctor app · sign in, today list, patient file (D-01, D-02, D-03, EX-10)."""
from dlib import *

LL({
 't.signin': ('دخول الدكتور · QZero', 'Doctor sign in · QZero'), 't.otp': ('كود التحقق · QZero', 'Verification code · QZero'), 't.bio': ('البصمة · QZero', 'Biometric unlock · QZero'),
 't.today': ('اليوم · QZero', 'Today · QZero'), 't.pfile': ('ملف المريض · QZero', 'Patient file · QZero'), 't.noaccess': ('ملف المريض · بدون صلاحية · QZero', 'Patient file · no access · QZero'),
 # sign in
 'si.h': ('أهلاً يا دكتور', 'Welcome, doctor'), 'si.sub': ('ادخل بموبايلك. مفيش كلمة سر.', 'Sign in with your mobile. No password.'),
 'si.phone': ('رقم الموبايل', 'Mobile number'), 'si.ph': ('10 xxxx xxxx', '10 xxxx xxxx'), 'si.send': ('ابعتلي الكود', 'Send me the code'),
 'si.note': ('الحساب بيتفتح بدعوة من العيادة. لو مش لاقي دعوتك كلّم صاحب العيادة.', 'Accounts open by invitation from the clinic. If you have no invitation, ask the clinic owner.'),
 # otp
 'ot.h': ('اكتب الكود', 'Enter the code'), 'ot.sub': ('بعتنا كود من 6 أرقام على +20 10 1234 5678', 'We sent a 6-digit code to +20 10 1234 5678'),
 'ot.resend': ('ابعت الكود تاني بعد', 'Resend the code in'), 'ot.verify': ('تأكيد', 'Verify'), 'ot.voice': ('ما وصلش؟ بعد 3 محاولات تقدر تطلب الكود بمكالمة.', 'Not arriving? After 3 failed tries you can get the code by a voice call.'),
 'ot.code': ('كود التحقق', 'Verification code'),
 # biometric
 'bi.h': ('افتح بالبصمة المرة الجاية', 'Unlock with your fingerprint next time'), 'bi.sub': ('بتدخل أسرع، وبياناتك في أمان على جهازك.', 'Sign in faster, with your data safe on your device.'),
 'bi.on': ('فعّل البصمة', 'Turn on biometrics'), 'bi.skip': ('مش دلوقتي', 'Not now'),
 'bi.note': ('QZero ما بتستلمش بصمتك. الجهاز بس هو اللي بيتحقق منها.', 'QZero never receives your biometrics. Only your device checks them.'),
 # today
 'td.hi': ('صباح الخير يا دكتورة سارة', 'Good morning, Dr. Sara'), 'td.sub': ('الخميس 26 نوفمبر · عيادة النور', 'Thursday, Nov 26 · Al Nour Clinic'),
 'td.now': ('دلوقتي في الكشف', 'In session now'), 'td.open': ('افتح الملف', 'Open the file'), 'td.progress': ('4 من 12', '4 of 12'), 'td.done': ('اتكشف عليهم', 'seen so far'),
 'td.kpi1': ('منتظرين', 'Waiting'), 'td.kpi2': ('دقيقة انتظار', 'min avg wait'), 'td.kpi3': ('ما حضروش', 'No-shows'),
 'td.min': ('12', '12'), 'td.list': ('مرضى النهارده', 'Today\'s patients'), 'td.next': ('نادِ التالي', 'Call next'),
 'td.late': ('أنا متأخر', 'I\'m running late'), 'td.t1': ('ألم في أعلى المعدة من 3 أيام', 'Epigastric pain · 3 days'), 'td.t2': ('متابعة ضغط', 'Blood pressure follow-up'),
 'td.t3': ('كحة من أسبوع', 'Cough for a week'), 'td.t4': ('متابعة سكر', 'Diabetes follow-up'),
 'td.arr': ('وصلت 5:48 م', 'Arrived 5:48 PM'), 'td.arr2': ('الميعاد 6:20 م', 'Slot 6:20 PM'), 'td.arr3': ('الميعاد 6:40 م · مؤكد بالتليفون', 'Slot 6:40 PM · confirmed by phone'),
 'td.alert': ('طلب تأكيد إضافي من العيادة', 'Extra confirmation requested by the clinic'),
 # patient file
 'pf.back': ('رجوع للقايمة', 'Back to the list'), 'pf.title': ('ملف المريض', 'Patient file'),
 'pf.acc': ('صلاحية كاملة · الزيارة دي بس', 'Full access · this visit only'), 'pf.allergy': ('حساسية: بنسلين', 'Allergy: penicillin'),
 'pf.allergyS': ('مؤكدة من د. هبة فؤاد · 2022', 'Confirmed by Dr. Heba Fouad · 2022'),
 'pf.sum': ('ملخص قبل الزيارة', 'Pre-visit summary'), 'pf.sumS': ('من ملفه فقط، وبدون تخمين. كل نقطة ليها مصدرها.', 'From his file only, nothing inferred. Every point has its source.'),
 'pf.s1': ('الشكوى: ألم في أعلى المعدة من 3 أيام، بيزيد بعد الأكل', 'Complaint: upper stomach pain for 3 days, worse after meals'), 'pf.s1s': ('المصدر: نموذج الحجز اليوم', 'Source: today\'s booking form'),
 'pf.s2': ('ضغط مرتفع من 2019 على أملوديبين 5 مجم', 'Hypertension since 2019 on amlodipine 5 mg'), 'pf.s2s': ('المصدر: زيارة 12 أكتوبر · مؤكد من الدكتور', 'Source: visit Oct 12 · doctor-confirmed'),
 'pf.s3': ('آخر تحاليل: HbA1c 5.9% (سبتمبر)', 'Latest labs: HbA1c 5.9% (September)'), 'pf.s3s': ('المصدر: مستند رفعه المريض', 'Source: document uploaded by the patient'),
 'pf.s4': ('مفيش بيانات عن قرحة سابقة', 'No data about a previous ulcer'), 'pf.s4s': ('ناقص في الملف. اسأل المريض.', 'Missing from the file. Ask the patient.'),
 'pf.meds': ('أدوية حالية', 'Current medicines'), 'pf.m1': ('أملوديبين 5 مجم · مرة يومياً', 'Amlodipine 5 mg · once a day'), 'pf.m2': ('أوميجا 3 · من عنده', 'Omega-3 · added by him'),
 'pf.chronic': ('أمراض مزمنة', 'Chronic conditions'), 'pf.c1': ('ضغط مرتفع', 'Hypertension'),
 'pf.start': ('ابدأ الزيارة', 'Start the visit'), 'pf.hist': ('التاريخ كامل', 'Full history'), 'pf.src': ('المصدر', 'Source'),
 # no access
 'na.h': ('منى خالد', 'Mona Khaled'), 'na.banner': ('المريضة لسه ما سمحتش بفتح ملفها', 'The patient has not allowed access to her file yet'),
 'na.bannerS': ('شايف الحجز وعلامة الحساسية بس.', 'You can see the booking and the allergy flag only.'),
 'na.bk': ('الحجز', 'The booking'), 'na.bk1': ('النهارده 6:20 م · رقم 08', 'Today 6:20 PM · number 08'), 'na.flag': ('علامة حساسية', 'Allergy flag'), 'na.flagV': ('فيه حساسية مسجلة', 'An allergy is on record'),
 'na.req': ('ابعت طلب وصول', 'Send an access request'), 'na.reqS': ('المريضة بتوافق من تطبيقها وتحدد المدة والصلاحية.', 'She approves from her app and chooses the scope and duration.'),
 'na.manual': ('اكتب ملاحظة يدوي', 'Write a note manually'),
})

def hello():
    return ('<div class="flex items-center gap-3 pt-1">%s<div class="min-w-0 flex-1"><h1 class="t-h">%s</h1><p class="t-note">%s</p></div>'
            '<a class="icon-btn" href="%s" %s>%s<span class="absolute end-2.5 top-2.5 size-3 rounded-full bg-danger-600 ring-2 ring-surface" aria-hidden="true"></span></a></div>'
            % (avatar('س', ''), x('td.hi'), x('td.sub'), href('dnotifs'), xa(aria_label='common.notifs'), ic('bell', 'size-6')))

# ---------------------------------------------------------------- D-01 sign in / otp / biometric
body = ('<main id="main" tabindex="-1" class="screen-body flex flex-col">'
        '<div class="mt-10 flex items-center gap-3"><span class="grid size-14 place-items-center rounded-2xl bg-brand-600 text-2xl font-extrabold text-white" aria-hidden="true">Q</span><span class="text-3xl font-extrabold">QZero</span></div>'
        '<h1 class="t-q mt-10">%s</h1><p class="t-lead mt-2">%s</p>'
        '<label class="t-label mt-8 block" for="ph">%s</label><div class="mt-2 flex gap-2" dir="ltr"><span class="grid min-h-14 place-items-center rounded-2xl border border-[var(--glass-line)] bg-[var(--glass-strong)] px-4 font-bold">+20</span>'
        '<input id="ph" class="input" type="tel" inputmode="tel" autocomplete="tel-national" %s></div>'
        '<p class="t-note mt-6">%s</p></main>' % (x('si.h'), x('si.sub'), x('si.phone'), xa(placeholder='si.ph'), x('si.note')))
screen('signin', 't.signin', body + cta(btn('si.send', 'dotp', 'primary', None, 'arrow-right')))

body = (appbar('signin') + '<main id="main" tabindex="-1" class="screen-body"><h1 class="t-q mt-2">%s</h1><p class="t-lead mt-2" dir="auto">%s</p>'
        '<div class="otp mt-8" role="group" %s>%s</div>'
        '<p class="t-note mt-5">%s <b dir="ltr" data-countdown="48">0:48</b></p><p class="t-note mt-3">%s</p></main>'
        % (x('ot.h'), x('ot.sub'), xa(aria_label='ot.code'),
           ''.join('<input inputmode="numeric" maxlength="1" autocomplete="%s" aria-label="%d" value="%s">' % ('one-time-code' if i == 0 else 'off', i + 1, v) for i, v in enumerate('48217 ')),
           x('ot.resend'), x('ot.voice')))
screen('dotp', 't.otp', body + cta(btn('ot.verify', 'bio', 'primary')))

body = ('<main id="main" tabindex="-1" class="screen-body flex flex-col items-center text-center"><div class="mt-16 grid size-36 place-items-center rounded-full hero" aria-hidden="true">%s</div>'
        '<h1 class="t-q mt-10">%s</h1><p class="t-lead mt-3">%s</p><p class="t-note mt-6 flex items-start gap-2 text-start">%s<span>%s</span></p></main>'
        % (ic('fingerprint', 'size-16'), x('bi.h'), x('bi.sub'), ic('lock', 'mt-0.5 size-5 flex-none'), x('bi.note')))
screen('bio', 't.bio', body + cta(btn('bi.on', 'today', 'primary', 'fingerprint'), btn('bi.skip', 'today', 'line')))

# ---------------------------------------------------------------- D-02 today
def prow(letter, name, age, why, status, n, to='pfile', extra=''):
    return ('<li><a class="flex items-center gap-3 py-3 no-underline" href="%s">%s<span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note block">%s · %s</span>%s</span>'
            '<span class="flex flex-col items-end gap-1.5">%s%s</span></a></li>') % (
            href(to), ticket(n), x(name), x(age), x(why), extra, status_chip(status), '')
hero = ('<section class="hero mt-4 p-5" aria-labelledby="now-h"><div class="flex items-start justify-between gap-3"><div class="min-w-0"><p class="hero-sub flex items-center gap-2 text-small font-bold">%s%s</p>'
        '<h2 id="now-h" class="mt-2 text-2xl font-extrabold">%s</h2><p class="hero-sub mt-1">%s · <span dir="ltr">#07</span></p></div>'
        '<div class="ring" style="--p:33" role="img" %s><span dir="ltr">4/12</span></div></div>'
        '<div class="mt-4 flex gap-2"><a class="btn btn-white btn-sm flex-1" href="%s">%s</a><a class="btn btn-sm flex-1 border-white/40 bg-white/15 text-white" href="%s">%s</a></div></section>') % (
        ic('circle-dot', 'size-4'), x('td.now'), x('p.ahmed'), x('td.t1'), xa(aria_label='td.progress'), href('pfile'), x('td.open'), href('late'), x('td.late'))
kpi = ('<ul class="mt-3 grid grid-cols-3 gap-2.5">%s</ul>' % ''.join(
    '<li class="card p-3 text-center"><p class="fig-sm" dir="ltr">%s</p><p class="t-note">%s</p></li>' % (v, x(k)) for v, k in (('3', 'td.kpi1'), (x('td.min'), 'td.kpi2'), ('0', 'td.kpi3'))))
lst = ('<section class="card mt-3 px-4 py-2" aria-labelledby="pl-h"><h2 id="pl-h" class="pt-2 font-bold">%s</h2><ul class="rows">%s%s%s%s</ul></section>' % (
    x('td.list'),
    prow('م', 'p.mona', 'p.monaA', 'td.t2', 'checked', '08', 'noaccess', '<span class="mt-0.5 block text-small font-semibold text-success-700">%s</span>' % x('td.arr')),
    prow('ي', 'p.youssef', 'p.youssefA', 'td.t3', 'confirmed', '09', 'pfile', '<span class="mt-0.5 block text-small text-ink-600">%s</span>' % x('td.arr2')),
    prow('ح', 'p.hassan', 'p.hassanA', 'td.t4', 'risk', '10', 'pfile', '<span class="mt-0.5 block text-small font-semibold text-danger-700">%s</span>' % x('td.alert')),
    prow('ن', 'p.nour', 'p.nourA', 'td.t2', 'done', '06', 'pfile')))
screen('today', 't.today', '<main id="main" tabindex="-1" class="screen-body">%s%s%s%s</main>' % (hello(), hero, kpi, lst) + tabbar('today'))

# ---------------------------------------------------------------- D-03 patient file + AI pre-visit summary
def src(kind, key_s, key_t, to=None):
    icon = {'ok': 'badge-check', 'self': 'user-round', 'missing': 'alert-circle'}[kind]
    tone = {'ok': 'text-success-700', 'self': 'text-ink-700', 'missing': 'text-warning-700'}[kind]
    return ('<li class="flex gap-3 py-3"><span class="mt-0.5 %s">%s</span><span class="min-w-0 flex-1"><b class="block font-semibold">%s</b><span class="t-note block">%s</span></span></li>' % (tone, ic(icon, 'size-5'), x(key_t), x(key_s)))
body = (appbar('today', 'pf.title') + '<main id="main" tabindex="-1" class="screen-body">'
        '<div class="flex items-center gap-3">%s<div class="min-w-0 flex-1"><h1 class="t-h">%s</h1><p class="t-note">%s · <span dir="ltr">#07</span></p></div>%s</div>'
        '<p class="mt-3">%s</p>'
        '<div class="banner banner-danger mt-3" role="alert">%s<span><b class="block">%s</b><span class="font-normal">%s</span></span></div>'
        '<section class="card mt-3" aria-labelledby="sum-h"><div class="flex flex-wrap items-center justify-between gap-2"><h2 id="sum-h" class="font-bold">%s</h2>%s</div><p class="t-note mt-1">%s</p>'
        '<ul class="mt-2 divide-y divide-[var(--glass-line)]">%s%s%s%s</ul></section>'
        '<section class="card mt-3" aria-labelledby="md-h"><h2 id="md-h" class="font-bold">%s</h2><ul class="rows mt-1"><li>%s</li><li>%s</li></ul><h3 class="mt-3 font-bold">%s</h3><p class="mt-1">%s</p></section>'
        '<a class="mt-3 flex min-h-12 items-center justify-center gap-2 font-semibold text-brand-700 underline" href="%s">%s%s</a></main>' % (
            avatar('أ'), x('p.ahmed'), x('p.ahmedA'), status_chip('session'),
            chip(ic('shield-check', 'size-4') + x('pf.acc'), 'bg-success-50 text-success-700 border border-success-border'),
            ic('shield-alert', 'size-5'), x('pf.allergy'), x('pf.allergyS'),
            x('pf.sum'), ai_badge(), x('pf.sumS'),
            src('self', 'pf.s1s', 'pf.s1'), src('ok', 'pf.s2s', 'pf.s2'), src('self', 'pf.s3s', 'pf.s3'), src('missing', 'pf.s4s', 'pf.s4'),
            x('pf.meds'), row('pill', x('pf.m1'), None), row('pill', x('pf.m2'), None), x('pf.chronic'), x('pf.c1'),
            href('pfile'), ic('history', 'size-5'), x('pf.hist')))
screen('pfile', 't.pfile', body + cta(btn('pf.start', 'consent', 'primary', 'mic')))

# ---------------------------------------------------------------- EX-10 no profile access
body = (appbar('today', 'pf.title') + '<main id="main" tabindex="-1" class="screen-body">'
        '<div class="flex items-center gap-3">%s<div class="min-w-0 flex-1"><h1 class="t-h">%s</h1><p class="t-note">%s · <span dir="ltr">#08</span></p></div>%s</div>'
        '<div class="banner banner-warn mt-4" role="status">%s<span><b class="block">%s</b><span class="font-normal">%s</span></span></div>'
        '<section class="card mt-3"><dl class="kv"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl></section>'
        '<section class="card mt-3"><h2 class="font-bold">%s</h2><p class="t-note mt-1">%s</p></section></main>' % (
            avatar('م'), x('p.mona'), x('p.monaA'), status_chip('checked'),
            ic('lock-keyhole', 'size-5'), x('na.banner'), x('na.bannerS'),
            x('na.bk'), x('na.bk1'), x('na.flag'), x('na.flagV'), x('na.req'), x('na.reqS')))
screen('noaccess', 't.noaccess', body + cta(btn('na.req', 'pfile', 'primary', 'key-round'), btn('na.manual', 'declined', 'line', 'pen-line')))
