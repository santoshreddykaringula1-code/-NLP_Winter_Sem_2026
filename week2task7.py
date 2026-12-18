text = "你好世界"

print("Original Chinese Text:")
print(text)

print("\nUTF-8 Encoding:")
utf8_data = text.encode('utf-8')
print(utf8_data)

print("\nUTF-8 Decoding:")
print(utf8_data.decode('utf-8'))

print("\nANSI Encoding:")
try:
    ansi_data = text.encode('cp1252')
    print(ansi_data)
except UnicodeEncodeError:
    print("Chinese characters cannot be represented in Windows-1252.")

print("\nUTF-8 Byte Length:", len(utf8_data))