import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
perms = ["POST_NOTIFICATIONS", "VIBRATE", "RECEIVE_BOOT_COMPLETED", "SCHEDULE_EXACT_ALARM"]
add = "".join('    <uses-permission android:name="android.permission.%s" />\n' % x for x in perms if x not in s)
s = s.replace("<application", add + "    <application", 1)
open(p, "w", encoding="utf-8").write(s)
print("manifest patched")
