"""Doctor app: shared sample people and small components (used by every dscreens_*.py)."""
from lib import *

def LL(d):
    for k, (ar, en) in d.items():
        L(k, ar, en)

LL({
 'common.notifs': ('الإشعارات', 'Notifications'), 'common.add': ('إضافة', 'Add'), 'common.send': ('إرسال', 'Send'), 'common.edit': ('تعديل', 'Edit'),
 'common.open': ('فتح', 'Open'), 'common.more': ('المزيد', 'More'), 'common.confirm': ('تأكيد', 'Confirm'), 'common.later': ('لاحقاً', 'Later'),
 'common.yes': ('أيوه', 'Yes'), 'common.no': ('لأ', 'No'),
 # people (sample content)
 'p.me': ('د. سارة علي', 'Dr. Sara Ali'), 'p.meSpec': ('باطنة · عيادة النور', 'Internal medicine · Al Nour Clinic'),
 'p.ahmed': ('أحمد محمود', 'Ahmed Mahmoud'), 'p.mona': ('منى خالد', 'Mona Khaled'), 'p.youssef': ('يوسف حسن', 'Youssef Hassan'),
 'p.hassan': ('حسن إبراهيم', 'Hassan Ibrahim'), 'p.nour': ('نور عادل', 'Nour Adel'),
 'p.ahmedA': ('45 سنة', '45 years'), 'p.monaA': ('32 سنة', '32 years'), 'p.youssefA': ('6 سنين · مع ولي الأمر', '6 years · with guardian'),
 'p.hassanA': ('58 سنة', '58 years'), 'p.nourA': ('29 سنة', '29 years'),
 # statuses (booking lifecycle, BRD section 5)
 'st.session': ('في الكشف', 'In session'), 'st.waiting': ('في الانتظار', 'Waiting'), 'st.checked': ('وصل', 'Checked in'),
 'st.confirmed': ('مؤكد', 'Confirmed'), 'st.done': ('تم الكشف', 'Completed'), 'st.risk': ('احتمال عدم الحضور', 'No-show risk'),
 'ai.label': ('مسودة ذكاء اصطناعي · لازم تراجعها', 'AI draft · you review it'),
 'ai.short': ('ذكاء اصطناعي', 'AI'),
})

def ai_badge(key='ai.label'):
    return chip(ic('sparkles', 'size-4') + x(key), 'bg-ai-50 text-ai-700 border border-ai-border')

def status_chip(kind):
    cls = {'session': 'bg-brand-600 text-white', 'waiting': 'bg-warning-50 text-warning-700 border border-warning-border', 'checked': 'bg-success-50 text-success-700 border border-success-border',
           'confirmed': 'bg-ink-100 text-ink-800', 'done': 'bg-ink-100 text-ink-700', 'risk': 'bg-danger-50 text-danger-700 border border-danger-border'}[kind]
    return chip(x('st.' + kind), cls)

def pavatar(letter, cls=''):
    return avatar(letter, cls)

def ticket(n):
    return '<span class="grid size-12 shrink-0 place-items-center rounded-2xl bg-brand-100 text-lg font-extrabold text-brand-800" dir="ltr">%s</span>' % n
