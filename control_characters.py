
# \'	چاپ کوتیشن
# \"	چاپ دابل کوتیشن
# \n	خط جدید
# \\	چاپ بک اسلش
# \f	Form Feed
# \r	سر سطر رفتن
# \0	چاپ فضای خالی
# \t	حرکت به صورت افقی
# \a	صدای بیپ
# \v	حرکت به صورت عمودی
# \b	حرکت به عقب
# \u	چاپ کاراکتر یونیکد

print("\'Lurem Ipsum\'")
# result:
# 'Lurem Ipsum'
print("***")
print("\"Lurem Ipsum\"")
# result:
# "Lurem Ipsum"
print("***")
print("Lurem\nIpsum")
# result:
# Lurem
# Ipsum
print("***")
print("\\Lurem Ipsum\\")
# result:
# \Lurem Ipsum\
print("***")
print("Lurem\fIpsum")
# result:
# Lurem
# Ipsum
print("***")
print("Lurem Ipsum\rthis is")
# result:
# this ispsum
print("***")
print("Lurem\0Ipsum")
# result:
# LuremIpsum
print("***")
print("Lurem\tIpsum")
# result:
# Lurem   Ipsum
print("***")
print("\a")
# result:
# 
print("***")
print("Lurem\vIpsum")
# result:
# Lurem
# Ipsum
print("***")
print("Lurem \b\b\bIpsum")
# result:
# LurIpsum
print("***")
print("\u0266")
# result: 
# ɦ
