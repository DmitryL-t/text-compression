file = open('wiki_singapore.bytes', 'rb')
b = file.read()
file.close()
def decompress(b):
	bits = []
	for i in b:
		bits += [int(_) for _ in bin(i)[2:].zfill(8)]
	L = int(''.join([str(_) for _ in bits[:3]]), 2)
	bits = bits[3:len(bits) - (8 - L - 3) % 8]
	bytes_ = []
	l2 = ['199', '195', ' = ', '[[Category:', ' as ', 'also ', '|newspaper=', 'books.google.com/books?id=', '===', 'Malaysia', 'which ', 'February', 'that ', 'his', 'language', 'national']
	l1 = ['196', '200', '202', 'from ', 'was ', 'October', '|website=', "{{", '<ref name="', '>\r', '|location=', 'January', '{{cite news |', 'year', 'are', '|first', '|last', '|publisher=', '|date=', '. ', '|url-status=', 'August', 'https://web.archive.org/web/', '|archive-url=', '|archive-date=', '|access-date=', 'http://', '<ref>', '</ref>', '|title=', '\r\n', 'www.']
	l = ['201', 'in ', 'and ', ' ', '}}', 'https://', 'of ', 'to', 'f>', ', ', 'the ', '[[', ']]', 'Singapore', 'url', 'on']
	n = len(bits)
	i = 0
	while i < n:
		f1 = bits[i]
		if f1 == 0:
			x = int(''.join([str(_) for _ in bits[i + 1:i + 9]]), 2)
			bytes_.append(x)
			i += 1 + 8
		else:
			f2 = bits[i + 1]
			if f2 == 0:
				k = int(''.join([str(_) for _ in bits[i + 2:i + 2 + 4]]), 2)
				bytes_ += bytes(l[k], 'utf-8')
				i += 2 + 4
			else:
				f3 = bits[i + 2]
				if f3 == 0:
					k = int(''.join([str(_) for _ in bits[i + 3:i + 3 + 5]]), 2)
					bytes_ += bytes(l1[k], 'utf-8')
					i += 3 + 5
				else:
					k = int(''.join([str(_) for _ in bits[i + 3:i + 3 + 4]]), 2)
					bytes_ += bytes(l2[k], 'utf-8')
					i += 3 + 4
	return bytes(bytes_)

decompressed = decompress(b)
print(decompressed == b)
