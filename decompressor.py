file = open('wiki_singapore.bytes', 'rb')
b = file.read()
file.close()
def decompress(b):
	bits = []
	for i in b:
		bits += [int(_) for _ in bin(i)[2:].zfill(8)]
	L = int(''.join([str(_) for _ in bits[:3]]), 2)
	bits = bits[3:len(bits) - (8 - L - 3) % 8]

	bytes_ = bytearray()

	l2 = ['June', 'May', 'that ', 'his', ' = ', 'was ', 'March', 'which ', 'April', 'from ', 'July', 'Malaysia', '|newspaper=', 'are', 'January', 'December']
	l1 = ['language', 'year', '. ', ' as ', 'September', 'August', 'November', 'national', 'October', '|website=', '|last', 'February', '|first', '200', '\r\n', 'books.google.com/books?id=', '<ref name="', '|location=', '}}', '{{', '202', '|date=', 'in ', 'to', 'f>', '{{cite news |', ', ', '[[', ']]', '<ref>', 'www.', 'and ']
	l = ['of ', 'http://', '</ref>', '|publisher=', '201', 'url', '|title=', '|url-status=', 'the ', '|archive-url=', '|archive-date=', 'on', '|access-date=', 'https://', 'https://web.archive.org/web/', 'Singapore']
	
	l2 = [bytes(i, 'utf-8') for i in l2]
	l1 = [bytes(i, 'utf-8') for i in l1]
	l = [bytes(i, 'utf-8') for i in l]
	n = len(bits)
	i = 0
	while i < n:
		f1 = bits[i]
		if f1 == 1:
			index = int(''.join([str(_) for _ in bits[i + 1:i + 1 + 5]]), 2)
			x = ord('a') + index if index <= 25 else ord(' ') if index == 26 else ord('0') + (index - 27)
			bytes_.append(x)
			i += 1 + 5
		else:
			f2 = bits[i + 1]
			if f2 == 1:
				index = int(''.join([str(_) for _ in bits[i + 2:i + 2 + 5]]), 2)
				x = ord('A') + index if index <= 25 else ord('-') if index == 26 else ord('5') + (index - 27)
				bytes_.append(x)
				i += 2 + 5
			else:
				f3 = bits[i + 2]
				if f3 == 0:
					x = int(''.join([str(_) for _ in bits[i + 3:i + 3 + 8]]), 2)
					bytes_.append(x)
					i += 3 + 8
				else:
					f4 = bits[i + 3]
					if f4 == 1:
						k = int(''.join([str(_) for _ in bits[i + 4:i + 4 + 4]]), 2)
						bytes_ += l[k]
						i += 4 + 4
					else:
						f5 = bits[i + 4]
						if f5 == 0:
							k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 5]]), 2)
							bytes_ += l1[k]
							i += 5 + 5
						else:
							k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 4]]), 2)
							bytes_ += l2[k]
							i += 5 + 4

	return bytes(bytes_)

decompressed = decompress(b)
file = open('wiki_x.txt', 'rb')
b = file.read()
file.close()
print(decompressed == b)
