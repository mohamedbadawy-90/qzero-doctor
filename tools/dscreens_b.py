"""Doctor app · the visit: consent, recording, drafting, note review, prescription, sent, A4 (D-04..D-09, EX-07..09, FR-08, FR-22, FR-33)."""
from dlib import *

LL({
 't.consent': ('موافقة التسجيل · QZero', 'Recording consent · QZero'), 't.declined': ('المريض رفض التسجيل · QZero', 'Patient declined recording · QZero'),
 't.rec': ('التسجيل · QZero', 'Recording · QZero'), 't.recoff': ('التسجيل بدون إنترنت · QZero', 'Recording offline · QZero'), 't.drafting': ('المسودة · QZero', 'Drafting · QZero'),
 't.review': ('مراجعة الملاحظة · QZero', 'Review the note · QZero'), 't.source': ('مصدر الجملة · QZero', 'Sentence source · QZero'),
 't.rx': ('الروشتة · QZero', 'Prescription · QZero'), 't.allergy': ('تنبيه حساسية · QZero', 'Allergy alert · QZero'), 't.sent': ('اتبعتت · QZero', 'Sent · QZero'), 't.a4': ('معاينة الروشتة المطبوعة · QZero', 'Printed prescription preview · QZero'),
 # consent D-04
 'cs.title': ('موافقة التسجيل', 'Recording consent'), 'cs.h': ('المريض موافق إنك تسجّل الكشف؟', 'Does the patient agree to record the visit?'),
 'cs.sub': ('اسأله بصوت عالي قبل ما تبدأ. التسجيل بيتحول لملاحظة مكتوبة، والصوت بيتمسح بعد 30 يوم من اعتماد الملاحظة.', 'Ask out loud before you start. The recording becomes a written note, and the audio is deleted 30 days after you approve the note.'),
 'cs.chk': ('المريض وافق على التسجيل', 'The patient agreed to the recording'), 'cs.log': ('بيتسجل باسمك (د. سارة علي) في سجل المراجعة.', 'This is logged under your name (Dr. Sara Ali) in the audit trail.'),
 'cs.start': ('ابدأ التسجيل', 'Start recording'), 'cs.decline': ('المريض رفض', 'Patient declines'), 'cs.need': ('أكّد موافقة المريض عشان التسجيل يبدأ.', 'Confirm the patient\'s consent to start recording.'),
 # declined EX-07
 'dc.h': ('مفيش تسجيل. اكتب بإيدك.', 'No recording. Write it yourself.'), 'dc.sub': ('الرفض اتسجل. مفيش صوت هيتحفظ.', 'The refusal is logged. No audio will be kept.'),
 'dc.cc': ('الشكوى', 'Complaint'), 'dc.ex': ('الفحص', 'Examination'), 'dc.dx': ('التشخيص', 'Diagnosis'), 'dc.plan': ('الخطة', 'Plan'), 'dc.next': ('اكتب الروشتة', 'Write the prescription'),
 # recording D-05
 'rc.title': ('التسجيل', 'Recording'), 'rc.on': ('بيسجّل', 'Recording'), 'rc.pause': ('إيقاف مؤقت', 'Pause'), 'rc.stop': ('إنهاء الكشف', 'End the visit'),
 'rc.hint': ('كمّل كلامك عادي. التسجيل بيشتغل لحد ما تنهي.', 'Keep talking normally. It records until you end the visit.'),
 'rc.cons': ('موافقة المريض اتسجلت 5:58 م', 'Patient consent logged 5:58 PM'), 'rc.manual': ('اكتب ملاحظة يدوي', 'Write a note manually'),
 # offline EX-09
 'ro.banner': ('مفيش إنترنت. التسجيل شغال ومتشفّر على الجهاز.', 'No internet. Recording continues, encrypted on the device.'), 'ro.sub': ('هيترفع أول ما النت يرجع، وبعدها المسودة بتتجهّز.', 'It uploads when the connection returns, then the draft is prepared.'),
 'ro.queue': ('في الانتظار للرفع', 'Waiting to upload'), 'ro.size': ('4:12 د · 3.8 ميجا', '4:12 min · 3.8 MB'),
 # drafting D-06
 'dr.h': ('بجهّز المسودة…', 'Preparing the draft…'), 'dr.sub': ('بيفرّغ الكلام، ويرتّبه شكوى وتاريخ وفحص وتشخيص وخطة.', 'Transcribing the conversation and sorting it into complaint, history, examination, diagnosis and plan.'),
 'dr.s1': ('تحويل الصوت لنص', 'Transcribing the audio'), 'dr.s2': ('ترتيب الملاحظة', 'Structuring the note'), 'dr.s3': ('تجهيز مسودة الروشتة', 'Drafting the prescription'),
 'dr.note': ('بتاخد أقل من دقيقة. ممكن تستنى هنا، وهنبلّغك أول ما تخلص.', 'Takes under a minute. Stay here, we\'ll tell you when it is ready.'), 'dr.go': ('افتح المسودة', 'Open the draft'),
 # review D-07
 'rv.title': ('مراجعة الملاحظة', 'Review the note'), 'rv.h': ('مراجعة الملاحظة', 'Review the note'),
 'rv.hint': ('اضغط أي جملة تشوف مكانها في التسجيل. الجمل الصفرا ملهاش مصدر.', 'Tap a sentence to see where it is in the recording. Yellow sentences have no source.'),
 'rv.cc': ('الشكوى', 'Chief complaint'), 'rv.cc1': ('ألم في أعلى المعدة من 3 أيام', 'Upper stomach pain for 3 days'), 'rv.cc2': ('بيزيد بعد الأكل', 'worse after meals'),
 'rv.hx': ('التاريخ', 'History'), 'rv.hx1': ('ضغط مرتفع على أملوديبين', 'Hypertension on amlodipine'), 'rv.hx2': ('مفيش قرحة سابقة', 'No history of peptic ulcer'),
 'rv.ex': ('الفحص', 'Examination'), 'rv.ex1': ('حنان بسيط في أعلى البطن', 'Mild tenderness in the upper abdomen'),
 'rv.dx': ('التشخيص', 'Diagnosis'), 'rv.dx1': ('التهاب معدة محتمل', 'Probable gastritis'), 'rv.plan': ('الخطة', 'Plan'), 'rv.plan1': ('أدوية، ومتابعة بعد أسبوعين', 'Medicines, follow-up in two weeks'),
 'rv.warn': ('جملة بلا مصدر في التسجيل. راجعها أو احذفها.', 'A sentence with no source in the recording. Review or delete it.'),
 'rv.approve': ('اعتمد الملاحظة', 'Approve the note'), 'rv.edit': ('عدّل بالصوت', 'Edit by voice'), 'rv.saved': ('مفيش حاجة بتتحفظ في الملف قبل ما تعتمد.', 'Nothing is saved to the record until you approve.'),
 # source sheet
 'sr.h': ('مصدر الجملة', 'Sentence source'), 'sr.q': ('"بيوجعني فوق المعدة من تلات أيام، ولما باكل بيزيد."', '"It hurts above my stomach for three days, and it gets worse when I eat."'),
 'sr.who': ('المريض · 01:12', 'Patient · 01:12'), 'sr.play': ('شغّل المقطع', 'Play the clip'), 'sr.close': ('إغلاق', 'Close'),
 # rx D-08
 'rx.title': ('الروشتة', 'Prescription'), 'rx.h': ('الروشتة', 'Prescription'), 'rx.draft': ('مسودة من الملاحظة المعتمدة. أكّد كل سطر.', 'Drafted from the approved note. Confirm each line.'),
 'rx.d1': ('أوميبرازول 20 مجم', 'Omeprazole 20 mg'), 'rx.d1s': ('كبسولة قبل الفطار · 14 يوم', 'One capsule before breakfast · 14 days'),
 'rx.d2': ('أموكسيسيلين 500 مجم', 'Amoxicillin 500 mg'), 'rx.d2s': ('كبسولة كل 8 ساعات · 7 أيام', 'One capsule every 8 hours · 7 days'),
 'rx.d3': ('جافيسكون شراب', 'Gaviscon syrup'), 'rx.d3s': ('ملعقة بعد الأكل · 7 أيام', 'One spoon after meals · 7 days'),
 'rx.cat': ('من كتالوج الأدوية', 'From the drug catalogue'), 'rx.review': ('محتاج مراجعة', 'Review'),
 'rx.add': ('أضف دواء', 'Add a medicine'), 'rx.next': ('المتابعة بعد', 'Follow-up after'), 'rx.nextV': ('أسبوعين · 10 ديسمبر', '2 weeks · Dec 10'), 'rx.nextS': ('هيتحجز تلقائي للمريض.', 'It is booked for the patient automatically.'),
 'rx.alert': ('تنبيه حساسية: فيه دواء بيتعارض مع البنسلين', 'Allergy alert: a medicine conflicts with penicillin'), 'rx.alertGo': ('راجع التنبيه', 'Review the alert'),
 'rx.approve': ('اعتمد وابعت', 'Approve and send'), 'rx.blocked': ('الاعتماد متوقف لحد ما تراجع التنبيه', 'Approval is blocked until you review the alert'),
 # allergy AC-09
 'al.h': ('أموكسيسيلين من عائلة البنسلين', 'Amoxicillin belongs to the penicillin family'), 'al.sub': ('أحمد محمود عنده حساسية بنسلين، مؤكدة من د. هبة فؤاد سنة 2022.', 'Ahmed Mahmoud has a penicillin allergy, confirmed by Dr. Heba Fouad in 2022.'),
 'al.opt1': ('احذف الدواء من الروشتة', 'Remove the medicine from the prescription'), 'al.opt2': ('بدّله بدواء من عائلة تانية', 'Swap it for a different family'),
 'al.ack': ('أنا شايف التنبيه وبكمّل على مسؤوليتي', 'I have seen the alert and continue on my own responsibility'), 'al.log': ('اعترافك بيتسجل في سجل المراجعة باسمك وبالوقت.', 'Your acknowledgement is logged with your name and the time.'),
 'al.back': ('رجوع للروشتة', 'Back to the prescription'), 'al.remove': ('احذف الدواء', 'Remove the medicine'),
 # sent D-09
 'sn.h': ('الروشتة اتبعتت', 'Prescription sent'), 'sn.sub': ('أحمد محمود هيلاقيها في تطبيقه دلوقتي.', 'Ahmed Mahmoud will find it in his app right now.'),
 'sn.1': ('الروشتة الرقمية وصلت للمريض', 'Digital prescription delivered to the patient'), 'sn.2': ('الروشتة المطبوعة A4 جاهزة للختم', 'The A4 print is ready for the stamp'),
 'sn.3': ('تذكير الأدوية اتفعّل للمريض', 'Medicine reminders are set for the patient'), 'sn.4': ('المتابعة اتحجزت: 10 ديسمبر', 'Follow-up booked: Dec 10'),
 'sn.print': ('اطبع الروشتة', 'Print the prescription'), 'sn.next': ('نادِ المريض التالي', 'Call the next patient'), 'sn.prev': ('شوف شكلها المطبوع', 'See how it prints'),
 # a4 FR-22.2
 'a4.title': ('الروشتة المطبوعة', 'Printed prescription'), 'a4.clinic': ('عيادة النور', 'Al Nour Clinic'), 'a4.doc': ('د. سارة علي · أخصائي باطنة', 'Dr. Sara Ali · Internal medicine'),
 'a4.pt': ('المريض: أحمد محمود · 45 سنة', 'Patient: Ahmed Mahmoud · 45 years'), 'a4.date': ('26 نوفمبر 2026', 'Nov 26, 2026'), 'a4.advice': ('نصيحة: تجنّب الأكل الحار والقهوة. ارفع راسك عند النوم.', 'Advice: avoid spicy food and coffee. Raise your head when sleeping.'),
 'a4.sig': ('توقيع الدكتور', 'Doctor\'s signature'), 'a4.stamp': ('مكان ختم العيادة', 'Clinic stamp area'), 'a4.code': ('كود التحقق', 'Verification code'),
 'a4.note': ('الروشتة صالحة للصيدلية بعد ختم العيادة.', 'The prescription is valid at the pharmacy once the clinic stamps it.'), 'a4.share': ('مشاركة PDF', 'Share as PDF'), 'a4.printBtn': ('طباعة', 'Print'),
})

# ---------------------------------------------------------------- D-04 consent
body = (appbar('pfile', 'cs.title') + '<main id="main" tabindex="-1" class="screen-body"><div class="grid size-20 place-items-center rounded-full hero" aria-hidden="true">%s</div>'
        '<h1 class="t-q mt-5">%s</h1><p class="t-lead mt-2">%s</p>'
        '<label class="opt mt-6"><input class="peer sr-only" type="checkbox" checked><span class="opt-key" aria-hidden="true">%s</span><span class="font-semibold">%s</span>%s</label>'
        '<p class="t-note mt-3 flex items-start gap-2">%s<span>%s</span></p></main>' % (
            ic('mic', 'size-10'), x('cs.h'), x('cs.sub'), ic('check', 'size-4'), x('cs.chk'), ic('check', 'opt-check'), ic('clipboard-check', 'mt-0.5 size-5 flex-none'), x('cs.log')))
screen('consent', 't.consent', body + cta(btn('cs.start', 'rec', 'primary', 'mic'), btn('cs.decline', 'declined', 'line')))

# ---------------------------------------------------------------- EX-07 declined
def field(k, kk, v=''):
    return '<div class="mt-3"><label class="t-label" for="%s">%s</label><textarea id="%s" class="input mt-1.5" rows="2">%s</textarea></div>' % (k, x(kk), k, v)
body = (appbar('consent', 'cs.title') + '<main id="main" tabindex="-1" class="screen-body"><h1 class="t-q mt-1">%s</h1><p class="t-lead mt-2">%s</p>%s%s%s%s</main>' % (
        x('dc.h'), x('dc.sub'), field('f1', 'dc.cc', ''), field('f2', 'dc.ex'), field('f3', 'dc.dx'), field('f4', 'dc.plan')))
screen('declined', 't.declined', body + cta(btn('dc.next', 'rx', 'primary', 'pill')))

# ---------------------------------------------------------------- D-05 recording (+ offline variant)
bars = ''.join('<i style="--h:%d%%;--d:%.2fs"></i>' % (h, i * .07) for i, h in enumerate([30, 55, 80, 45, 95, 60, 35, 75, 50, 88, 40, 70, 28, 62, 85, 48, 92, 56, 32, 68, 44, 78, 36, 60]))
def rec_body(offline):
    top = ('<div class="banner banner-warn mt-2" role="status">%s<span><b class="block">%s</b><span class="font-normal">%s</span></span></div>' % (ic('wifi-off', 'size-5'), x('ro.banner'), x('ro.sub'))) if offline else ''
    q = ('<div class="card mt-3 flex items-center gap-3">%s<span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note" dir="auto">%s</span></span></div>' % (ic('cloud-upload', 'size-6') if False else ic('upload', 'size-6'), x('ro.queue'), x('ro.size'))) if offline else ''
    return (appbar('consent', 'rc.title') + '<main id="main" tabindex="-1" class="screen-body">%s'
            '<section class="hero mt-2 p-6 text-center"><p class="hero-sub flex items-center justify-center gap-2 font-bold"><span class="rec-dot" aria-hidden="true"></span>%s</p>'
            '<p class="mt-2 text-6xl font-light" dir="ltr" aria-live="off">%s</p><div class="wave mt-3 text-white" aria-hidden="true">%s</div></section>%s'
            '<p class="t-note mt-4 text-center">%s</p><p class="t-note mt-2 flex items-center justify-center gap-2 text-center">%s<span>%s</span></p></main>'
            % (top, x('rc.on'), '04:12' if offline else '02:47', bars, q, x('rc.hint'), ic('badge-check', 'size-5 text-success-700'), x('rc.cons')))
screen('rec', 't.rec', rec_body(False) + cta(btn('rc.pause', 'rec', 'line', 'pause'), btn('rc.stop', 'drafting', 'primary', 'square')))
screen('recoff', 't.recoff', rec_body(True) + cta(btn('rc.pause', 'recoff', 'line', 'pause'), btn('rc.stop', 'drafting', 'primary', 'square')))

# ---------------------------------------------------------------- D-06 drafting
steps = ''.join('<li class="flex items-center gap-3 py-3"><span class="grid size-9 place-items-center rounded-full %s">%s</span><span class="font-semibold">%s</span></li>' % (c, i, x(k))
                for c, i, k in (('bg-success-50 text-success-700', ic('check', 'size-5'), 'dr.s1'), ('bg-success-50 text-success-700', ic('check', 'size-5'), 'dr.s2'), ('bg-brand-100 text-brand-800', ic('sparkles', 'size-5'), 'dr.s3')))
body = ('<main id="main" tabindex="-1" class="screen-body flex flex-col"><div class="mt-12 flex justify-center"><div class="grid size-28 place-items-center rounded-full hero" aria-hidden="true">%s</div></div>'
        '<h1 class="t-q mt-8 text-center">%s</h1><p class="t-lead mt-2 text-center">%s</p><div role="status"><ul class="card mt-6 divide-y divide-[var(--glass-line)] px-4 py-1">%s</ul></div><p class="t-note mt-4 text-center">%s</p></main>' % (
        ic('sparkles', 'size-12'), x('dr.h'), x('dr.sub'), steps, x('dr.note')))
screen('drafting', 't.drafting', body + cta(btn('dr.go', 'review', 'primary')))

# ---------------------------------------------------------------- D-07 review (+ source sheet variant)
def sent(kind, key, pressed=False):
    cls = 'sent sent-nosrc' if kind == 'nosrc' else 'sent'
    return '<button type="button" class="%s" aria-pressed="%s">%s</button>' % (cls, 'true' if pressed else 'false', x(key))
def review(open_sheet):
    body = (appbar('rec', 'rv.title', '<span class="icon-btn" aria-hidden="true"></span>') + '<main id="main" tabindex="-1" class="screen-body">'
            '<div class="flex flex-wrap items-center gap-2">%s</div><p class="t-note mt-2">%s</p>'
            '<section class="card mt-3" aria-labelledby="h-cc"><h2 id="h-cc" class="font-bold">%s</h2><p class="mt-2 leading-10">%s %s</p></section>'
            '<section class="card mt-3" aria-labelledby="h-hx"><h2 id="h-hx" class="font-bold">%s</h2><p class="mt-2 leading-10">%s %s</p></section>'
            '<div class="banner banner-warn mt-3" role="status">%s<span>%s</span></div>'
            '<section class="card mt-3" aria-labelledby="h-ex"><h2 id="h-ex" class="font-bold">%s</h2><p class="mt-2 leading-10">%s</p></section>'
            '<section class="card mt-3" aria-labelledby="h-dx"><h2 id="h-dx" class="font-bold">%s</h2><p class="mt-2 leading-10">%s</p><h3 class="mt-3 font-bold">%s</h3><p class="mt-1 leading-10">%s</p></section>'
            '<p class="t-note mt-3 flex items-center gap-2">%s<span>%s</span></p></main>' % (
                ai_badge(), x('rv.hint'),
                x('rv.cc'), sent('src', 'rv.cc1', open_sheet), sent('src', 'rv.cc2'),
                x('rv.hx'), sent('src', 'rv.hx1'), sent('nosrc', 'rv.hx2'),
                ic('alert-circle', 'size-5'), x('rv.warn'),
                x('rv.ex'), sent('src', 'rv.ex1'), x('rv.dx'), sent('src', 'rv.dx1'), x('rv.plan'), sent('src', 'rv.plan1'),
                ic('lock', 'size-4 flex-none'), x('rv.saved')))
    if open_sheet:
        body += ('<div class="scrim" aria-hidden="true"></div><section class="sheet" role="dialog" aria-modal="true" aria-labelledby="sr-h"><div class="grab" aria-hidden="true"></div><h2 id="sr-h" class="font-bold">%s</h2>'
                 '<blockquote class="mt-3 rounded-2xl bg-brand-50 p-4 leading-8">%s</blockquote><p class="t-note mt-2">%s</p>'
                 '<div class="mt-4 grid gap-2.5">%s%s</div></section>' % (x('sr.h'), x('sr.q'), x('sr.who'), btn('sr.play', 'source', 'primary', 'play'), btn('sr.close', 'review', 'line')))
    return body
screen('review', 't.review', review(False) + cta(btn('rv.approve', 'rx', 'primary', 'check'), btn('rv.edit', 'review', 'line', 'mic')))
screen('source', 't.source', review(True))

# ---------------------------------------------------------------- D-08 prescription + allergy (AC-09)
def drug(title, sub, flag=None, danger=False):
    chipx = ''
    if flag == 'cat': chipx = chip(ic('badge-check', 'size-4') + x('rx.cat'), 'bg-success-50 text-success-700 border border-success-border')
    if flag == 'rev': chipx = chip(ic('alert-circle', 'size-4') + x('rx.review'), 'bg-warning-50 text-warning-700 border border-warning-border')
    if danger: chipx = chip(ic('shield-alert', 'size-4') + x('al.chip'), 'bg-danger-50 text-danger-700 border border-danger-border')
    return ('<li class="flex items-start gap-3 py-3"><span class="row-ico">%s</span><span class="min-w-0 flex-1"><b class="block">%s</b><span class="t-note block">%s</span><span class="mt-1.5 block">%s</span></span>'
            '<button type="button" class="icon-btn" %s>%s</button></li>') % (ic('pill', 'size-5'), x(title), x(sub), chipx, xa(aria_label='common.edit'), ic('pen-line', 'size-5'))
L('al.chip', 'يتعارض مع الحساسية', 'Conflicts with allergy')
def rx_body(blocked):
    a = ('<div role="alert" class="mt-3"><a class="banner banner-danger no-underline" href="%s">%s<span class="flex-1"><b class="block">%s</b></span><span class="font-bold underline">%s</span></a></div>' % (href('allergy'), ic('shield-alert', 'size-5'), x('rx.alert'), x('rx.alertGo')))
    return (appbar('review', 'rx.title') + '<main id="main" tabindex="-1" class="screen-body"><div class="flex flex-wrap items-center gap-2">%s</div><p class="t-note mt-2">%s</p>%s'
            '<section class="card mt-3 px-4 py-1"><ul class="divide-y divide-[var(--glass-line)]">%s%s%s</ul><button type="button" class="mt-1 flex min-h-12 w-full items-center justify-center gap-2 font-semibold text-brand-700">%s%s</button></section>'
            '<section class="card mt-3"><h2 class="font-bold">%s</h2><p class="mt-1 font-semibold">%s</p><p class="t-note">%s</p></section></main>' % (
                ai_badge(), x('rx.draft'), a if blocked else '',
                drug('rx.d1', 'rx.d1s', 'cat'), drug('rx.d2', 'rx.d2s', None, blocked), drug('rx.d3', 'rx.d3s', 'rev'),
                ic('plus', 'size-5'), x('rx.add'), x('rx.next'), x('rx.nextV'), x('rx.nextS')))
screen('rx', 't.rx', rx_body(True) + cta('<p class="t-note text-center">%s</p>' % x('rx.blocked'), '<a class="btn btn-primary" href="%s" aria-disabled="true" role="link">%s%s</a>' % (href('sent'), ic('send', 'size-5'), x('rx.approve'))))

body = (appbar('rx', 'rx.title') + '<main id="main" tabindex="-1" class="screen-body"><div class="grid size-20 place-items-center rounded-full bg-danger-50 text-danger-700" aria-hidden="true">%s</div>'
        '<h1 class="t-q mt-5">%s</h1><p class="t-lead mt-2">%s</p>'
        '<ul class="mt-5 grid gap-2.5"><li><a class="opt no-underline" href="%s"><span class="opt-key" aria-hidden="true">1</span><span class="font-semibold">%s</span></a></li><li><a class="opt no-underline" href="%s"><span class="opt-key" aria-hidden="true">2</span><span class="font-semibold">%s</span></a></li></ul>'
        '<label class="opt mt-4"><input class="peer sr-only" type="checkbox"><span class="opt-key" aria-hidden="true">%s</span><span class="font-semibold">%s</span>%s</label>'
        '<p class="t-note mt-3 flex items-start gap-2">%s<span>%s</span></p></main>' % (
            ic('shield-alert', 'size-10'), x('al.h'), x('al.sub'), href('rx'), x('al.opt1'), href('rx'), x('al.opt2'), ic('check', 'size-4'), x('al.ack'), ic('check', 'opt-check'),
            ic('clipboard-check', 'mt-0.5 size-5 flex-none'), x('al.log')))
screen('allergy', 't.allergy', body + cta(btn('al.back', 'sent', 'primary', 'check'), btn('al.remove', 'rx', 'line', 'trash-2')))

# ---------------------------------------------------------------- D-09 sent + A4 preview
ok = ''.join('<li class="flex items-center gap-3 py-3"><span class="grid size-9 flex-none place-items-center rounded-full bg-success-50 text-success-700">%s</span><span class="font-semibold">%s</span></li>' % (ic('check', 'size-5'), x(k)) for k in ('sn.1', 'sn.2', 'sn.3', 'sn.4'))
body = ('<main id="main" tabindex="-1" class="screen-body"><div class="mt-8 flex justify-center"><div class="grid size-24 place-items-center rounded-full hero" aria-hidden="true">%s</div></div><h1 class="t-q mt-6 text-center">%s</h1><p class="t-lead mt-2 text-center">%s</p>'
        '<ul class="card mt-6 divide-y divide-[var(--glass-line)] px-4 py-1">%s</ul><a class="mt-4 flex min-h-12 items-center justify-center gap-2 font-semibold text-brand-700 underline" href="%s">%s%s</a></main>' % (
        ic('check-check', 'size-12'), x('sn.h'), x('sn.sub'), ok, href('a4'), ic('file-text', 'size-5'), x('sn.prev')))
screen('sent', 't.sent', body + cta(btn('sn.print', 'a4', 'primary', 'printer'), btn('sn.next', 'today', 'line')))

paper = ('<section class="rounded-2xl bg-white p-4 text-[#0F172A] shadow-lift" style="--color-ink-500:#566579;--color-ink-600:#475569" aria-label="A4">'
         '<div class="flex items-start justify-between gap-3 border-b-2 border-[#0A5A9E] pb-2"><div><p class="text-lg font-extrabold text-[#0A5A9E]">%s</p><p class="text-small">%s</p></div><span class="grid size-10 place-items-center rounded-lg bg-[#0A5A9E] font-extrabold text-white" aria-hidden="true">Q</span></div>'
        '<p class="mt-2 text-small">%s</p><p class="text-small text-[#475569]">%s</p>'
        '<ol class="mt-3 grid gap-2 text-small"><li><b>1.</b> %s <span class="block text-[#475569]">%s</span></li><li><b>2.</b> %s <span class="block text-[#475569]">%s</span></li><li><b>3.</b> %s <span class="block text-[#475569]">%s</span></li></ol>'
        '<p class="mt-3 rounded-lg bg-[#F1F5F9] p-2 text-small">%s</p>'
        '<div class="mt-4 grid grid-cols-3 items-end gap-2 text-center text-caption text-[#475569]"><div><div class="mx-auto h-10 w-16 border-b border-[#334155] font-serif text-xl italic text-[#0F172A]" aria-hidden="true">Sara Ali</div>%s</div>'
        '<div><div class="mx-auto grid size-14 place-items-center rounded-full border-2 border-dashed border-[#94A3B8]" aria-hidden="true">%s</div>%s</div><div><div class="mx-auto w-14">%s</div><span dir="ltr">RX-4821-93</span></div></div></section>') % (
    x('a4.clinic'), x('a4.doc'), x('a4.pt'), x('a4.date'), x('rx.d1'), x('rx.d1s'), x('rx.d2'), x('rx.d2s'), x('rx.d3'), x('rx.d3s'), x('a4.advice'),
    x('a4.sig'), ic('stamp', 'size-6 text-[#64748B]'), x('a4.stamp'), qr_svg(11, 21))
body = (appbar('sent', 'a4.title') + '<main id="main" tabindex="-1" class="screen-body">%s<p class="t-note mt-3 text-center">%s</p></main>' % (paper, x('a4.note')))
screen('a4', 't.a4', body + cta(btn('a4.printBtn', 'a4', 'primary', 'printer'), btn('a4.share', 'a4', 'line', 'share-2')))
