"""Doctor app · states: empty, offline, error, loading."""
from dlib import *

LL({
 't.empty': ('مفيش مرضى · QZero', 'No patients · QZero'), 't.offline': ('بدون إنترنت · QZero', 'Offline · QZero'), 't.error': ('حصلت مشكلة · QZero', 'Something went wrong · QZero'), 't.loading': ('بيحمّل · QZero', 'Loading · QZero'),
 'em.h': ('مفيش مرضى النهارده', 'No patients today'), 'em.sub': ('لما حد يحجز هيظهر هنا. تقدر تضيف مواعيد من جدولك.', 'When someone books, they show up here. You can add slots from your schedule.'), 'em.go': ('افتح جدولي', 'Open my schedule'),
 'of.h': ('مفيش إنترنت', 'You are offline'), 'of.sub': ('قايمة اليوم اللي اتحمّلت قبل كده لسه ظاهرة. التسجيل شغال ومتشفّر، وهيترفع لما النت يرجع.', 'The list you loaded earlier is still here. Recording works, encrypted, and uploads when you are back online.'),
 'of.retry': ('جرّب تاني', 'Try again'),
 'er.h': ('حصلت مشكلة', 'Something went wrong'), 'er.sub': ('ما قدرناش نحمّل البيانات. بياناتك في أمان. جرّب تاني.', 'We could not load the data. Your data is safe. Try again.'), 'er.retry': ('جرّب تاني', 'Try again'),
 'ld.h': ('بحمّل مرضى اليوم', 'Loading today\'s patients'),
})
def state(icon, h, sub, ctas, tone='bg-brand-100 text-brand-800', tabs=True):
    return ('<main id="main" tabindex="-1" class="screen-body flex flex-col items-center justify-center text-center"><div class="grid size-24 place-items-center rounded-full %s" aria-hidden="true">%s</div>'
            '<h1 class="t-q mt-6">%s</h1><p class="t-lead mt-2 max-w-xs">%s</p></main>' % (tone, ic(icon, 'size-12'), x(h), x(sub)))
screen('empty', 't.empty', state('calendar-days', 'em.h', 'em.sub', None) + cta(btn('em.go', 'sched', 'primary')))
screen('offline', 't.offline', '<div class="banner banner-warn mx-4 mt-2" role="status">%s<span>%s</span></div>' % (ic('wifi-off', 'size-5'), x('of.h')) + state('wifi-off', 'of.h', 'of.sub', None, 'bg-warning-50 text-warning-700') + cta(btn('of.retry', 'today', 'primary', 'refresh-cw')))
screen('error', 't.error', state('alert-circle', 'er.h', 'er.sub', None, 'bg-danger-50 text-danger-700') + cta(btn('er.retry', 'today', 'primary', 'refresh-cw')))
sk = ''.join('<li class="card flex items-center gap-3 p-4"><span class="skel size-12 rounded-2xl"></span><span class="flex-1"><span class="skel block h-4 w-2/3"></span><span class="skel mt-2 block h-3 w-1/2"></span></span></li>' for _ in range(5))
screen('loading', 't.loading', '<main id="main" tabindex="-1" class="screen-body" aria-busy="true"><h1 class="t-h mt-2">%s</h1><div role="status" aria-label="%s"><ul class="mt-4 grid gap-3">%s</ul></div></main>' % (x('ld.h'), esc(LOC['ld.h'][0]), sk))
