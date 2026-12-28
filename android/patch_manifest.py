# Añade al AndroidManifest los widgets, compartir y los permisos.
import sys, re
path = sys.argv[1]
s = open(path, encoding='utf-8').read()
def receiver(cls, label, info):
    return f"""        <receiver android:name=".{cls}" android:exported="false" android:label="{label}">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
            </intent-filter>
            <meta-data android:name="android.appwidget.provider" android:resource="@xml/{info}" />
        </receiver>
"""
extra = ''
if 'HoyWidget' not in s: extra += receiver('HoyWidget', 'Día a día · Hoy', 'widget_hoy_info')
if 'CalWidget' not in s: extra += receiver('CalWidget', 'Día a día · Calendario', 'widget_cal_info')
if 'TareasWidget' not in s: extra += receiver('TareasWidget', 'Día a día · Tareas', 'widget_tareas_info')
s = s.replace('</application>', extra + '    </application>', 1)
# compartir con la app: filtros dentro de MainActivity
if 'android.intent.action.SEND' not in s:
    m = re.search(r'<activity[^>]*android:name="\.MainActivity"[^>]*>', s, re.S)
    if m:
        end = s.index('</activity>', m.end())
        filters = ''.join(f"""
            <intent-filter>
                <action android:name="android.intent.action.{a}" />
                <category android:name="android.intent.category.DEFAULT" />
                <data android:mimeType="{t}" />
            </intent-filter>""" for a, t in [('SEND','text/plain'),('SEND','image/*'),('SEND','application/pdf'),('SEND_MULTIPLE','image/*')])
        s = s[:end] + filters + '\n        ' + s[end:]
perms = ['android.permission.ACCESS_COARSE_LOCATION', 'android.permission.ACCESS_FINE_LOCATION', 'android.permission.READ_MEDIA_IMAGES']
for perm in perms:
    if perm not in s:
        s = s.replace('</manifest>', f'    <uses-permission android:name="{perm}" />\n</manifest>', 1)
if 'android.permission.READ_EXTERNAL_STORAGE' not in s:
    s = s.replace('</manifest>', '    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" android:maxSdkVersion="32" />\n</manifest>', 1)
open(path, 'w', encoding='utf-8').write(s)
print('AndroidManifest actualizado')
