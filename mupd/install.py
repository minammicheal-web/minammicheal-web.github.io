"""Add (or refresh) M3 Studio in-app updates in one of Mina's apps.
Usage: python3 install.py <repo>   (the repo must be cloned at /home/claude/<repo>)
- injects mupd.html before </head> (or replaces the existing mupd block)
- copies M3Update.java into the app package and registers it as window.M3U
- adds REQUEST_INSTALL_PACKAGES and the install-result receiver to the manifest
The settings row "🔄 Check for updates" is added at runtime next to the Customer support row ([data-m3fb]).
"""
import sys, re, os, glob

HERE = os.path.dirname(os.path.abspath(__file__))
R = sys.argv[1]; root = '/home/claude/' + R
blk = open(HERE + '/mupd.html', encoding='utf-8').read().strip()

f = root + '/index.html'; s = open(f, encoding='utf-8').read()
if '<!-- mupd:start' in s:
    s = re.sub(r'<!-- mupd:start.*?<!-- mupd:end -->', lambda m: blk, s, count=1, flags=re.S)
else:
    i = s.index('</head>'); s = s[:i] + blk + '\n' + s[i:]
open(f, 'w', encoding='utf-8').write(s)

ja = glob.glob(root + '/android/app/src/main/java/com/mina/*/MainActivity.java')[0]
pk = ja.split('/com/mina/')[1].split('/')[0]
src = open(HERE + '/M3Update.java', encoding='utf-8').read().replace('package com.mina.APP;', 'package com.mina.%s;' % pk)
open(os.path.dirname(ja) + '/M3Update.java', 'w', encoding='utf-8').write(src)
j = open(ja, encoding='utf-8').read()
if 'new M3Update' not in j:
    a = 'web.addJavascriptInterface(new Bridge(), "Android");'; assert a in j, 'bridge line not found'
    j = j.replace(a, a + '\n        web.addJavascriptInterface(new M3Update(this, web, "%s"), "M3U");' % R, 1)
    open(ja, 'w', encoding='utf-8').write(j)

m = root + '/android/app/src/main/AndroidManifest.xml'; x = open(m, encoding='utf-8').read()
if 'REQUEST_INSTALL_PACKAGES' not in x:
    a = '<uses-permission android:name="android.permission.INTERNET" />'; assert a in x
    x = x.replace(a, a + '\n    <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES" />', 1)
if 'M3Update$Receiver' not in x:
    x = x.replace('</application>', '    <receiver android:name=".M3Update$Receiver" android:exported="false" />\n    </application>', 1)
open(m, 'w', encoding='utf-8').write(x)
print(R, 'ok', pk)
