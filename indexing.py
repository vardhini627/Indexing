Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Indexing]
>>> a="Vijayawada"
>>> a[0]
'V'
>>> a[6]
'w'
>>> a[3]
'a'
>>> a[8]
'd'
>>> a[0]+a[1]+a[2]+a[4]+a[5]+a[6]
'Vijyaw'
>>> a[0]+a[1]+a[2]+a[4]+a[5]+a[6]+a[7]+a[8]+a[9]
'Vijyawada'
>>> a="i am in class"
>>> a[8]+a[9]+a[10]+a[11]+a[12]
'class'
>>> a="i am learning python course"
>>> a[14]+a[15]+a[16]+a[17]+a[18]+a[19]
'python'
>>> a[5]+a[6]+a[7]+a[8]+a[9]+a[10]+a[11]+a[12]
'learning'
>>> a[21]+a[22]+a[23]+a[24]+a[25]+a[26]
'course'
>>> a="time is very precious"
>>> a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
'precious'
>>> a[8]+a[9]+a[10]+a[11]
'very'
>>> a[0]+a[1]+a[2]+a[3]
'time'
>>> 
>>> #negative indexing
>>> a="simple is better than complex"
>>> a[-28]+
SyntaxError: invalid syntax
>>> a[-29]+a[-28]+a[-27]+a[-26]+a[-25]+a[-24]+a[-23]
'simple '
>>> a[-12]+a[-11]+a[-10]+a[-9]+a[-8]
'than '
>>> a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
'better'
>>> a="i love python"
>>> a[-11]+a[-10]+a[-9]+a[-8]
'love'
>>> a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'python'
