import sys, re, os, glob, shutil
R = sys.argv[1]; root = '/home/claude/' + R
CFG = {'store': ('DayFit Store', 'store'), 'timesheet': ('Timesheet', 'timesheet'), 'expenses': ('Expenses', 'expenses'), 'medicine': ('Medicine', 'medicine'), 'planner': ('Planner', 'planner')}[R]
blk = open('/home/claude/m3fb/m3fb.html').read()
cfg = '<script id="m3fb-cfg">window.M3FB_CFG={app:%r,id:%r,repo:%r}</script>\n' % (CFG[0], CFG[1], R)
f = root + '/index.html'; s = open(f).read()
s = re.sub(r'<script id="m3fb-cfg">.*?</script>\n', '', s)
if '<!-- m3fb:start' in s: s = s[:s.index('<!-- m3fb:start')] + cfg + blk.strip() + s[s.index('<!-- m3fb:end -->') + len('<!-- m3fb:end -->'):]
else: i = s.index('</head>'); s = s[:i] + cfg + blk.strip() + '\n' + s[i:]
# settings entry
if 'data-m3fb' not in s.replace('[data-m3fb]', ''):
    EN = '<section class="card"><h3>Support</h3><div class="menu"><button data-m3fb><span class="ic">🎧</span>Customer support — report a problem or suggest an idea<span class="go">›</span></button></div></section>'
    if R == 'store':
        a = '    <h3>المزامنة والحماية والنسخ الاحتياطي</h3>'
        s = s.replace(a, '    <h3>الدعم</h3>\n    <div class="sw"><span>🎧 خدمة العملاء — مشكلة أو مقترح</span><button class="btn sec sm" data-m3fb>فتح</button></div>\n' + a, 1)
        a = "const I18N = `ج.م|EGP\n"
        s = s.replace(a, a + 'الدعم|Support\n🎧 خدمة العملاء — مشكلة أو مقترح|🎧 Customer support — a problem or an idea\n', 1)
    elif R == 'expenses':
        a = "<span class=\"go\">›</span></button>`).join('');"
        assert s.count(a) >= 1
        i = s.index("if(!setSub)$('setMenu').innerHTML=")
        j = s.index(a, i) + len(a) - 1
        s = s[:j] + "+'<button class=\"setbtn\" data-m3fb><span class=\"ic\">🎧</span><span class=\"t\"><b>Customer support</b><small>Report a problem or suggest an idea</small></span><span class=\"go\">›</span></button>'" + s[j:]
    else:
        a = "'<section class=\"card\"><h3>Data</h3>" if R != 'planner' else "h+='<section class=\"card\"><h3>Data</h3>"
        assert s.count(a) == 1, (R, s.count(a))
        s = s.replace(a, ("'" + EN + "'+\n    " + a) if R != 'planner' else ("h+='" + EN + "';\n " + a), 1)
open(f, 'w').write(s)
# java
ja = glob.glob(root + '/android/app/src/main/java/com/mina/*/MainActivity.java')[0]; pk = ja.split('/com/mina/')[1].split('/')[0]
open(os.path.dirname(ja) + '/M3Feedback.java', 'w').write(open('/home/claude/m3fb/M3Feedback.java').read().replace('package com.mina.APP;', 'package com.mina.%s;' % pk))
j = open(ja).read()
if 'new M3Feedback' not in j:
    a = 'web.addJavascriptInterface(new Bridge(), "Android");'; assert a in j
    j = j.replace(a, a + '\n        web.addJavascriptInterface(new M3Feedback(this, web), "M3");', 1); open(ja, 'w').write(j)
m = root + '/android/app/src/main/AndroidManifest.xml'; x = open(m).read()
if 'RECORD_AUDIO' not in x:
    x = x.replace('<uses-permission android:name="android.permission.INTERNET" />', '<uses-permission android:name="android.permission.INTERNET" />\n    <uses-permission android:name="android.permission.RECORD_AUDIO" />', 1); assert 'RECORD_AUDIO' in x; open(m, 'w').write(x)
print(R, 'ok', pk)
