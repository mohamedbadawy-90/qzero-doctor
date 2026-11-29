"""Doctor app · schedule, messages, account (D-10, D-11, D-12, FR-01.10, FR-07, FR-22.4, FR-36.5, FR-05.6)."""
from dlib import *

LL({
 't.sched': ('جدولي · QZero', 'My schedule · QZero'), 't.block': ('حجب وقت · QZero', 'Block time · QZero'), 't.late': ('أنا متأخر · QZero', 'Running late · QZero'), 't.slots': ('إضافة مواعيد · QZero', 'Add slots · QZero'),
 't.msgs': ('الرسايل · QZero', 'Messages · QZero'), 't.thread': ('محادثة · QZero', 'Conversation · QZero'),
 't.acct': ('حسابي · QZero', 'My account · QZero'), 't.appearance': ('الثيم والمظهر · QZero', 'Theme and appearance · QZero'), 't.sig': ('التوقيع والختم · QZero', 'Signature and stamp · QZero'),
 't.dnotifs': ('الإشعارات · QZero', 'Notifications · QZero'), 't.usage': ('استهلاك الكاتب الطبي · QZero', 'AI scribe usage · QZero'),
 # schedule
 'sc.h': ('جدولي', 'My schedule'), 'sc.sub': ('الخميس 26 نوفمبر · نمط المواعيد بالوقت · 15 دقيقة', 'Thursday, Nov 26 · time slots · 15 min'),
 'sc.block': ('احجب وقت', 'Block time'), 'sc.add': ('ضيف مواعيد', 'Add slots'), 'sc.late': ('أنا متأخر', 'Running late'),
 'sc.booked': ('محجوز', 'Booked'), 'sc.blocked': ('محجوب', 'Blocked'), 'sc.open': ('فاضي', 'Open'),
 'sc.r1': ('أحمد محمود', 'Ahmed Mahmoud'), 'sc.r2': ('منى خالد', 'Mona Khaled'), 'sc.r3': ('يوسف حسن', 'Youssef Hassan'), 'sc.r4': ('استراحة', 'Break'), 'sc.r5': ('حسن إبراهيم', 'Hassan Ibrahim'),
 'sc.legend': ('الألوان بتوضّح الحالة، والنص بيقولها كمان.', 'Colours show the status, and the text states it too.'),
 'day.1': ('خ', 'Th'), 'day.2': ('ج', 'Fr'), 'day.3': ('س', 'Sa'), 'day.4': ('أ', 'Su'), 'day.5': ('ن', 'Mo'), 'day.6': ('ث', 'Tu'), 'day.7': ('ر', 'We'),
 # block time
 'bl.h': ('احجب وقت', 'Block time'), 'bl.sub': ('المرضى مش هيقدروا يحجزوا في الوقت ده.', 'Patients will not be able to book in this time.'),
 'bl.day': ('اليوم', 'Day'), 'bl.dayV': ('الجمعة 27 نوفمبر', 'Friday, Nov 27'), 'bl.from': ('من', 'From'), 'bl.to': ('إلى', 'To'), 'bl.why': ('السبب (اختياري)', 'Reason (optional)'),
 'bl.whyV': ('مؤتمر طبي', 'Medical conference'), 'bl.warn': ('فيه 2 مريض محجوزين في الوقت ده. هيتبلّغوا ويتعرض عليهم مواعيد بديلة.', '2 patients are booked in this time. They will be notified and offered other times.'),
 'bl.save': ('احجب الوقت', 'Block the time'),
 # late
 'lt.h': ('متأخر قد إيه؟', 'How late are you?'), 'lt.sub': ('كل المرضى المحجوزين النهارده هيوصلهم إشعار، والمواعيد المتوقعة بتتحدّث.', 'Every patient booked today gets a notice and the expected times update.'),
 'lt.m1': ('10 دقايق', '10 minutes'), 'lt.m2': ('20 دقيقة', '20 minutes'), 'lt.m3': ('30 دقيقة', '30 minutes'), 'lt.m4': ('45 دقيقة', '45 minutes'),
 'lt.prev': ('رسالة المرضى', 'Message to patients'), 'lt.msg': ('د. سارة متأخرة 20 دقيقة. مواعيدكم اتحدّثت تلقائي.', 'Dr. Sara is running 20 minutes late. Your times were updated automatically.'),
 'lt.cnt': ('هتتبعت لـ 8 مرضى', 'Will be sent to 8 patients'), 'lt.send': ('ابعت الإشعار', 'Send the notice'),
 # add slots
 'ad.h': ('ضيف مواعيد', 'Add slots'), 'ad.sub': ('مواعيد إضافية بتظهر للمرضى على طول.', 'Extra slots show up for patients right away.'),
 'ad.day': ('اليوم', 'Day'), 'ad.dayV': ('النهارده 26 نوفمبر', 'Today, Nov 26'), 'ad.from': ('من', 'From'), 'ad.to': ('إلى', 'To'), 'ad.len': ('مدة الكشف', 'Visit length'),
 'ad.l1': ('10 د', '10 min'), 'ad.l2': ('15 د', '15 min'), 'ad.l3': ('20 د', '20 min'), 'ad.save': ('ضيف المواعيد', 'Add the slots'), 'ad.note': ('هتتضاف 4 مواعيد من 9:00 إلى 10:00 م.', '4 slots will be added from 9:00 to 10:00 PM.'),
 # messages
 'ms.h': ('الرسايل', 'Messages'), 'ms.note': ('ردودك ظاهرة لموظفي الاستقبال، وباسمك.', 'Your replies are visible to reception, under your name.'),
 'ms.m1': ('أحمد محمود', 'Ahmed Mahmoud'), 'ms.m1s': ('هل أقدر آخد الدواء مع الأكل؟', 'Can I take the medicine with food?'), 'ms.m1t': ('5:52 م', '5:52 PM'),
 'ms.m2': ('منى خالد', 'Mona Khaled'), 'ms.m2s': ('تمام، هبقى في الميعاد', 'OK, I will be on time'), 'ms.m2t': ('5:30 م', '5:30 PM'),
 'ms.m3': ('الاستقبال · عيادة النور', 'Reception · Al Nour Clinic'), 'ms.m3s': ('المريض 10 ما أكدش حضوره', 'Patient 10 has not confirmed'), 'ms.m3t': ('5:10 م', '5:10 PM'),
 'ms.unread': ('رسالة جديدة', 'New message'),
 # thread
 'th.title': ('أحمد محمود', 'Ahmed Mahmoud'), 'th.a': ('هل أقدر آخد الدواء مع الأكل؟', 'Can I take the medicine with food?'), 'th.a2': ('5:52 م', '5:52 PM'),
 'th.b': ('الأوميبرازول يتاخد قبل الفطار بنص ساعة. الباقي بعد الأكل.', 'Take the omeprazole half an hour before breakfast. The others after meals.'), 'th.b2': ('5:55 م · د. سارة علي', '5:55 PM · Dr. Sara Ali'),
 'th.q1': ('تمام، متابعة بعد أسبوعين', 'OK, follow up in two weeks'), 'th.q2': ('تعالى العيادة لو الألم زاد', 'Come to the clinic if the pain increases'), 'th.q3': ('ابعتلي نتيجة التحليل', 'Send me the lab result'),
 'th.sugg': ('موعد مقترح', 'Suggested time'), 'th.suggV': ('الخميس 10 ديسمبر · 6:20 م', 'Thursday, Dec 10 · 6:20 PM'), 'th.suggS': ('المريض بيقبله بضغطة.', 'The patient accepts with one tap.'),
 'th.ph': ('اكتب ردك', 'Write your reply'), 'th.send': ('إرسال', 'Send'),
 # account
 'ac.h': ('حسابي', 'My account'), 'ac.sig': ('التوقيع والختم', 'Signature and stamp'), 'ac.sigS': ('بيظهروا على الروشتة المطبوعة', 'They appear on the printed prescription'),
 'ac.app': ('الثيم والمظهر', 'Theme and appearance'), 'ac.appS': ('الألوان والوضع الداكن', 'Colours and dark mode'),
 'ac.not': ('الإشعارات', 'Notifications'), 'ac.notS': ('اختار اللي توصلك', 'Choose what reaches you'),
 'ac.use': ('استهلاك الكاتب الطبي', 'AI scribe usage'), 'ac.useS': ('138 من 200 زيارة الشهر ده', '138 of 200 visits this month'),
 'ac.lang': ('اللغة', 'Language'), 'ac.langS': ('عربي · English', 'Arabic · English'), 'ac.bio': ('الدخول بالبصمة', 'Biometric sign-in'),
 'ac.out': ('تسجيل الخروج', 'Sign out'), 'ac.ver': ('نسخة 1.0 · تصميم', 'Version 1.0 · design'),
 'ac.clinic': ('عيادة النور · فرع المعادي', 'Al Nour Clinic · Maadi branch'), 'ac.rate': ('4.8 · 312 تقييم', '4.8 · 312 reviews'),
 # appearance
 'ap.h': ('الثيم والمظهر', 'Theme and appearance'), 'ap.sub': ('اختار لون التطبيق من القايمة. بيتغيّر فوراً.', 'Pick the app colour from the list. It changes right away.'),
 'ap.pal': ('لون الثيم', 'Colour theme'), 'ap.mode': ('الوضع', 'Mode'), 'ap.auto': ('تلقائي', 'Auto'), 'ap.light': ('فاتح', 'Light'), 'ap.dark': ('داكن', 'Dark'),
 'ap.prev': ('معاينة', 'Preview'), 'ap.prevBtn': ('زرار أساسي', 'Primary button'), 'ap.prevCard': ('كارت زجاجي', 'Glass card'), 'ap.prevS': ('بيغيّر الأزرار والتبويب النشط وكارت الرئيسية والخلفية.', 'It changes the buttons, the active tab, the hero card and the background.'),
 'ap.style': ('الستايل', 'Style'), 'ap.glass': ('زجاجي', 'Glass'), 'ap.flat': ('ألوان مسطّحة', 'Flat colours'), 'ap.styleS': ('الزجاجي شفاف بـblur. المسطّح ألوان صريحة من غير شفافية.', 'Glass is translucent with blur. Flat is solid colours with no transparency.'),
 'ap.note': ('الاختيار بيتحفظ على الجهاز ده.', 'The choice is saved on this device.'),
 # signature
 'sg.h': ('التوقيع والختم', 'Signature and stamp'), 'sg.sub': ('بيتطبعوا على كل روشتة. الروشتة بتاخد آخر نسخة معتمدة.', 'They print on every prescription. It uses the latest approved version.'),
 'sg.s': ('التوقيع', 'Signature'), 'sg.st': ('الختم', 'Stamp'), 'sg.up': ('ارفع صورة', 'Upload an image'), 'sg.tip': ('صورة PNG بخلفية شفافة، أقل من 1 ميجا.', 'PNG with a transparent background, under 1 MB.'),
 'sg.ok': ('معتمد من العيادة', 'Approved by the clinic'), 'sg.pend': ('بانتظار اعتماد العيادة', 'Waiting for clinic approval'), 'sg.save': ('حفظ', 'Save'),
 # notifications
 'dn.h': ('الإشعارات', 'Notifications'), 'dn.1': ('أحمد محمود وصل العيادة', 'Ahmed Mahmoud has arrived'), 'dn.1s': ('وصل 5:48 م · رقم 07', 'Arrived 5:48 PM · number 07'),
 'dn.2': ('منى خالد وافقت على فتح ملفها', 'Mona Khaled allowed access to her file'), 'dn.2s': ('صلاحية كاملة · 30 يوم', 'Full access · 30 days'),
 'dn.3': ('رسالة جديدة من أحمد محمود', 'New message from Ahmed Mahmoud'), 'dn.3s': ('هل أقدر آخد الدواء مع الأكل؟', 'Can I take the medicine with food?'),
 'dn.4': ('حسن إبراهيم محتاج تأكيد إضافي', 'Hassan Ibrahim needs extra confirmation'), 'dn.4s': ('الاستقبال بيتابعه', 'Reception is following up'),
 'dn.5': ('الاستهلاك وصل 70% من الباقة', 'Usage reached 70% of the plan'), 'dn.5s': ('138 من 200 زيارة', '138 of 200 visits'),
 'dn.crit': ('الإشعارات المهمة (إلغاء الجلسة، تنبيه الحساسية) مش بتتقفل.', 'Critical notices (session cancelled, allergy alert) can\'t be turned off.'),
 # usage
 'us.h': ('استهلاك الكاتب الطبي', 'AI scribe usage'), 'us.sub': ('الباقة بتحدد عدد الزيارات اللي الكاتب الطبي يجهّز ملاحظتها كل شهر.', 'The plan sets how many visits per month the AI scribe can prepare notes for.'),
 'us.mine': ('زياراتك الشهر ده', 'Your visits this month'), 'us.clinic': ('العيادة كلها', 'The whole clinic'), 'us.clinicV': ('412 من 600', '412 of 600'),
 'us.warn': ('هنبلّغك عند 80% من الباقة.', 'We will notify you at 80% of the plan.'), 'us.cap': ('كل تسجيل ليه حد أقصى للطول.', 'Each recording has a length cap.'),
})

TABS_NOTE = ''
# ---------------------------------------------------------------- D-10 schedule
days = ''.join('<li><a class="grid min-h-16 w-12 place-items-center rounded-2xl no-underline %s" href="%s" %s><span class="text-caption font-semibold">%s</span><span class="text-lg font-extrabold" dir="ltr">%d</span></a></li>' % (
    'bg-brand-600 text-white' if i == 1 else 'card-flat', href('sched'), 'aria-current="date"' if i == 1 else '', x('day.%d' % i), 25 + i) for i in range(1, 8))
def slot(time, key, kind, status):
    tone = {'done': 'bg-ink-100 text-ink-700', 'session': 'bg-brand-600 text-white', 'booked': 'bg-brand-100 text-brand-800', 'blocked': 'bg-warning-50 text-warning-700 border border-warning-border', 'open': 'border border-dashed border-ink-400 text-ink-700'}[kind]
    name = '<b class="block">%s</b>' % x(key) if key else '<b class="block text-ink-600">%s</b>' % x('sc.open')
    return '<li class="flex items-center gap-3 py-2.5"><span class="w-16 text-small font-semibold" dir="ltr">%s</span><span class="min-w-0 flex-1 rounded-2xl px-3 py-2 %s">%s</span>%s</li>' % (
        time, tone, name, '<span class="sr-only">%s</span>' % status if False else '')
L('sc.stBooked', 'محجوز', 'Booked')
rows_ = [('5:30 م', 'sc.r1', 'session', 'st.session'), ('5:50 م', 'sc.r2', 'booked', 'st.checked'), ('6:20 م', 'sc.r3', 'booked', 'st.confirmed'), ('6:40 م', 'sc.r5', 'booked', 'st.risk'), ('7:00 م', None, 'open', 'sc.open'), ('7:20 م', 'sc.r4', 'blocked', 'sc.blocked')]
li = ''.join('<li class="flex items-center gap-3 py-2.5"><span class="w-[4.25rem] flex-none text-small font-bold" dir="ltr">%s</span><span class="min-w-0 flex-1 rounded-2xl px-3 py-2 %s"><b class="block">%s</b><span class="text-small">%s</span></span></li>' % (
    t, {'session': 'bg-brand-600 text-white', 'booked': 'bg-brand-100 text-brand-800', 'blocked': 'bg-warning-50 text-warning-700 border border-warning-border', 'open': 'border border-dashed border-ink-400 text-ink-700'}[kind],
    x(k) if k else x('sc.open'), x(st)) for t, k, kind, st in rows_)
body = ('<main id="main" tabindex="-1" class="screen-body"><div class="pt-2"><h1 class="t-h">%s</h1><p class="t-note">%s</p></div><ul class="hscroll mt-3">%s</ul>'
        '<section class="card mt-3 px-4 py-2" aria-label="%s"><ul class="divide-y divide-[var(--glass-line)]">%s</ul></section><p class="t-note mt-2">%s</p>'
        '<div class="mt-3 grid grid-cols-3 gap-2"><a class="btn btn-line btn-sm px-2" href="%s">%s</a><a class="btn btn-line btn-sm px-2" href="%s">%s</a><a class="btn btn-ink btn-sm px-2" href="%s">%s</a></div></main>' % (
        x('sc.h'), x('sc.sub'), days, 'جدول اليوم', li, x('sc.legend'), href('block'), x('sc.block'), href('slots'), x('sc.add'), href('late'), x('sc.late')))
screen('sched', 't.sched', body + tabbar('sched'))

def sel_field(fid, label, value):
    return '<div class="mt-3"><label class="t-label" for="%s">%s</label><input id="%s" class="input mt-1.5" value="%s"></div>' % (fid, x(label), fid, value)
body = (appbar('sched', 'bl.h') + '<main id="main" tabindex="-1" class="screen-body"><p class="t-lead">%s</p>%s<div class="grid grid-cols-2 gap-3">%s%s</div>%s'
        '<div class="banner banner-warn mt-4" role="status">%s<span>%s</span></div></main>' % (
        x('bl.sub'), sel_field('d', 'bl.day', 'الجمعة 27 نوفمبر'), sel_field('t1', 'bl.from', '12:00 م'), sel_field('t2', 'bl.to', '4:00 م'), sel_field('r', 'bl.why', 'مؤتمر طبي'), ic('alert-circle', 'size-5'), x('bl.warn')))
screen('block', 't.block', body + cta(btn('bl.save', 'sched', 'primary', 'ban')))

body = (appbar('sched', 'ad.h') + '<main id="main" tabindex="-1" class="screen-body"><p class="t-lead">%s</p>%s<div class="grid grid-cols-2 gap-3">%s%s</div>'
        '<fieldset class="mt-4"><legend class="t-label">%s</legend><div class="pick-grid mt-2">%s</div></fieldset><p class="t-note mt-4">%s</p></main>' % (
        x('ad.sub'), sel_field('d', 'ad.day', 'النهارده 26 نوفمبر'), sel_field('t1', 'ad.from', '9:00 م'), sel_field('t2', 'ad.to', '10:00 م'), x('ad.len'),
        ''.join('<label class="pick"><input class="sr-only" type="radio" name="len"%s>%s</label>' % (' checked' if i == 1 else '', x(k)) for i, k in enumerate(('ad.l1', 'ad.l2', 'ad.l3'))), x('ad.note')))
screen('slots', 't.slots', body + cta(btn('ad.save', 'sched', 'primary', 'calendar-plus')))

body = (appbar('sched', 'lt.h') + '<main id="main" tabindex="-1" class="screen-body"><p class="t-lead">%s</p><fieldset class="mt-4"><legend class="sr-only">%s</legend><div class="pick-grid">%s</div></fieldset>'
        '<section class="card mt-5"><h2 class="font-bold">%s</h2><p class="mt-2 rounded-2xl bg-brand-50 p-3 leading-7">%s</p><p class="t-note mt-2">%s</p></section></main>' % (
        x('lt.sub'), 'المدة', ''.join('<label class="pick"><input class="sr-only" type="radio" name="min"%s>%s</label>' % (' checked' if i == 1 else '', x(k)) for i, k in enumerate(('lt.m1', 'lt.m2', 'lt.m3', 'lt.m4'))), x('lt.prev'), x('lt.msg'), x('lt.cnt')))
screen('late', 't.late', body + cta(btn('lt.send', 'sched', 'primary', 'send')))

# ---------------------------------------------------------------- D-11 messages
def msg(letter, name, sub, tm, unread=False, to='thread'):
    return ('<li><a class="flex items-center gap-3 py-3 no-underline" href="%s">%s<span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note block truncate">%s</span></span>'
            '<span class="flex flex-col items-end gap-1"><span class="text-caption text-ink-600">%s</span>%s</span></a></li>') % (
            href(to), avatar(letter), x(name), x(sub), x(tm), ('<span class="grid min-w-5 place-items-center rounded-full bg-brand-600 px-1.5 text-caption font-bold text-white" aria-label="%s">1</span>' % esc(LOC['ms.unread'][0])) if unread else '')
body = ('<main id="main" tabindex="-1" class="screen-body"><div class="pt-2"><h1 class="t-h">%s</h1></div><div class="banner banner-info mt-3">%s<span class="font-normal">%s</span></div>'
        '<section class="card mt-3 px-4 py-1"><ul class="divide-y divide-[var(--glass-line)]">%s%s%s</ul></section></main>' % (
        x('ms.h'), ic('eye', 'size-5'), x('ms.note'), msg('أ', 'ms.m1', 'ms.m1s', 'ms.m1t', True), msg('م', 'ms.m2', 'ms.m2s', 'ms.m2t', True), msg('ر', 'ms.m3', 'ms.m3s', 'ms.m3t', True)))
screen('msgs', 't.msgs', body + tabbar('msgs'))

bub = lambda cls, k, tk: '<div class="max-w-[85%%] rounded-3xl px-4 py-3 %s"><p>%s</p><p class="mt-1 text-caption opacity-90">%s</p></div>' % (cls, x(k), x(tk))
body = (appbar('msgs', 'th.title') + '<main id="main" tabindex="-1" class="screen-body"><div class="flex flex-col gap-3">'
        '<div class="flex justify-start">%s</div><div class="flex justify-end">%s</div>'
        '<section class="card self-center" aria-label="%s"><p class="flex items-center gap-2 font-bold">%s%s</p><p class="mt-1 font-semibold" dir="auto">%s</p><p class="t-note">%s</p></section></div>'
        '<ul class="hscroll mt-4">%s</ul></main>' % (
        bub('bg-[var(--glass-strong)] text-ink-900 border border-[var(--glass-line)]', 'th.a', 'th.a2'), bub('bg-brand-600 text-white', 'th.b', 'th.b2'),
        'موعد مقترح', ic('calendar-clock', 'size-5'), x('th.sugg'), x('th.suggV'), x('th.suggS'),
        ''.join('<li><button type="button" class="pick">%s</button></li>' % x(k) for k in ('th.q1', 'th.q2', 'th.q3'))))
compose = ('<footer class="cta"><div class="flex items-center gap-2"><input class="input" %s><button type="button" class="btn btn-primary !min-h-14 !px-4" %s>%s</button></div></footer>' % (xa(placeholder='th.ph', aria_label='th.ph'), xa(aria_label='th.send'), ic('send', 'size-5 rtl:-scale-x-100')))
screen('thread', 't.thread', body + compose)

# ---------------------------------------------------------------- D-12 account
hero = ('<section class="hero mt-3 p-5"><div class="flex items-center gap-4">%s<div class="min-w-0"><h1 class="text-2xl font-extrabold">%s</h1><p class="hero-sub">%s</p><p class="hero-sub text-small">%s</p></div></div></section>' % (
    avatar('س', 'avatar-lg', 'sara'), x('p.me'), x('p.meSpec'), x('ac.rate')))
def arow(icon, k, ks, to): return '<li>%s</li>' % row(icon, x(k), x(ks), to)
rows = ''.join((arow('pen-tool', 'ac.sig', 'ac.sigS', 'sig'), arow('palette', 'ac.app', 'ac.appS', 'appearance'), arow('bell', 'ac.not', 'ac.notS', 'dnotifs'), arow('sparkles', 'ac.use', 'ac.useS', 'usage'), arow('languages', 'ac.lang', 'ac.langS', '#')))
bio = ('<li class="flex min-h-16 items-center gap-3.5 py-2"><span class="row-ico">%s</span><span class="row-main"><b id="bio-l">%s</b></span><label class="sw"><input type="checkbox" role="switch" checked aria-labelledby="bio-l"><span></span></label></li>' % (ic('fingerprint', 'size-5'), x('ac.bio')))
body = ('<main id="main" tabindex="-1" class="screen-body"><p class="t-note pt-2">%s</p>%s<section class="card mt-3 px-4 py-1"><ul class="rows">%s%s</ul></section>'
        '<a class="btn btn-line mt-4 w-full" href="%s">%s%s</a><p class="t-note mt-4 text-center">%s</p></main>' % (x('ac.clinic'), hero, rows, bio, href('signin'), ic('log-out', 'size-5'), x('ac.out'), x('ac.ver')))
screen('acct', 't.acct', body + tabbar('acct'))

# ---------------------------------------------------------------- theme dropdown (the colour themes)
SW = (('ocean', '#096AB3'), ('rose', '#C52049'), ('emerald', '#0D7351'), ('violet', '#6826D9'), ('sunset', '#AB470D'), ('graphite', '#5A687C'))
swatches = ''.join('<button type="button" class="swatch" data-palette-pick="%s" aria-pressed="false" %s><i style="background:%s"></i></button>' % (k, xa(aria_label='pal.' + k), c) for k, c in SW)
mode = ''.join('<label><input type="radio" name="mode" data-theme-set="%s">%s</label>' % (v, x(k)) for v, k in (('auto', 'ap.auto'), ('light', 'ap.light'), ('dark', 'ap.dark')))
stylesel = ''.join('<label><input type="radio" name="style" data-style-set="%s">%s</label>' % (v, x(k)) for v, k in (('glass', 'ap.glass'), ('flat', 'ap.flat')))
body = (appbar('acct', 'ap.h') + '<main id="main" tabindex="-1" class="screen-body"><p class="t-lead">%s</p>'
        '<label class="t-label mt-5 block" for="pal">%s</label><select id="pal" class="pal-select mt-2" data-palette-select></select><div class="pal-dots mt-2" role="group" %s>%s</div>'
        '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="seg mt-2">%s</div><p class="t-note mt-2">%s</p></fieldset>'
        '<fieldset class="mt-5"><legend class="t-label">%s</legend><div class="seg mt-2">%s</div></fieldset>'
        '<h2 class="mt-6 font-bold">%s</h2><section class="hero mt-2 p-5"><p class="text-xl font-extrabold">%s</p><p class="hero-sub mt-1">%s</p><span class="btn btn-white btn-sm mt-3" aria-hidden="true">%s</span></section>'
        '<section class="card mt-3"><b>%s</b><p class="t-note mt-1">%s</p></section><p class="t-note mt-4">%s</p></main>' % (
        x('ap.sub'), x('ap.pal'), xa(aria_label='ap.pal'), swatches, x('ap.style'), stylesel, x('ap.styleS'), x('ap.mode'), mode, x('ap.prev'), x('ap.prevBtn'), x('ap.prevS'), x('ap.prevBtn'), x('ap.prevCard'), x('ap.prevS'), x('ap.note')))
screen('appearance', 't.appearance', body)

# ---------------------------------------------------------------- signature and stamp
def upload(title, ok):
    return ('<section class="card mt-3"><div class="flex items-center justify-between gap-2"><h2 class="font-bold">%s</h2>%s</div>'
            '<div class="mt-3 grid h-28 place-items-center rounded-2xl border-2 border-dashed border-ink-400 bg-white text-[#0F172A]" aria-hidden="true">%s</div>'
            '<a class="btn btn-soft btn-sm mt-3 w-full" href="%s">%s%s</a></section>') % (
            x(title), chip(ic('badge-check' if ok else 'hourglass', 'size-4') + x('sg.ok' if ok else 'sg.pend'), 'bg-success-50 text-success-700 border border-success-border' if ok else 'bg-warning-50 text-warning-700 border border-warning-border'),
            '<span class="font-serif text-4xl italic">Sara Ali</span>' if title == 'sg.s' else ic('stamp', 'size-14 text-[#64748B]'), href('sig'), ic('upload', 'size-5'), x('sg.up'))
body = (appbar('acct', 'sg.h') + '<main id="main" tabindex="-1" class="screen-body"><p class="t-lead">%s</p>%s%s<p class="t-note mt-3">%s</p></main>' % (x('sg.sub'), upload('sg.s', True), upload('sg.st', False), x('sg.tip')))
screen('sig', 't.sig', body + cta(btn('sg.save', 'acct', 'primary')))

# ---------------------------------------------------------------- notifications center (FR-05.6)
def nrow(icon, k, ks, tone=''): return '<li>%s</li>' % row(icon, x(k), x(ks), None, '', tone)
body = (appbar('acct', 'dn.h') + '<main id="main" tabindex="-1" class="screen-body"><section class="card px-4 py-1"><ul class="rows">%s%s%s%s%s</ul></section><p class="t-note mt-3 flex items-start gap-2">%s<span>%s</span></p></main>' % (
        nrow('door-open', 'dn.1', 'dn.1s'), nrow('shield-check', 'dn.2', 'dn.2s'), nrow('message-circle', 'dn.3', 'dn.3s'), nrow('alert-circle', 'dn.4', 'dn.4s'), nrow('sparkles', 'dn.5', 'dn.5s'), ic('lock', 'size-4 mt-0.5 flex-none'), x('dn.crit')))
screen('dnotifs', 't.dnotifs', body)

# ---------------------------------------------------------------- AI usage (FR-36.5)
body = (appbar('acct', 'us.h') + '<main id="main" tabindex="-1" class="screen-body"><p class="t-lead">%s</p>'
        '<section class="hero mt-4 p-5"><div class="flex items-center justify-between gap-3"><div><p class="hero-sub font-semibold">%s</p><p class="fig mt-1" dir="ltr">138 / 200</p></div><div class="ring" style="--p:69" role="img" aria-label="69%%"><span dir="ltr">69%%</span></div></div></section>'
        '<section class="card mt-3"><div class="flex items-center justify-between"><b>%s</b><b dir="ltr">%s</b></div><div class="progress mt-3 rounded-full" role="progressbar" aria-valuemin="0" aria-valuemax="600" aria-valuenow="412" aria-label="%s"><span style="--p:69%%"></span></div></section>'
        '<p class="t-note mt-3 flex items-start gap-2">%s<span>%s</span></p><p class="t-note mt-2 flex items-start gap-2">%s<span>%s</span></p></main>' % (
        x('us.sub'), x('us.mine'), x('us.clinic'), x('us.clinicV'), esc(LOC['us.clinic'][0]), ic('bell', 'size-4 mt-0.5 flex-none'), x('us.warn'), ic('timer', 'size-4 mt-0.5 flex-none'), x('us.cap')))
screen('usage', 't.usage', body)
