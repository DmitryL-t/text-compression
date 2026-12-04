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

	l2 = ['|page=', '|newspaper=', 'books.google.com/books?id=', 'Malaysia', 'which ', 'that ', '|isbn=', 'December ', 'March ', 'language', 'June ', 'January ', 'September ', 'article', '199', 'April ', '196', 'was ', 'from ', 'November ', '|website=', 'national', 'May ', 'his', 'October ', 'July ', ' = ', 'August ', '<ref name="', '|location=', 'February ', 'world']
	l1 = ['{{cite news |', 'year', ' as ', 'are', '|first', '|last', '|url=http://', 'port', 'first', '|publisher=', '|url=https://', '|date=', '. ', '|url-status=', 'https://web.archive.org/web/', '|archive-url=', '|archive-date=', 'to ', '.com/', '200', 'http://', '|access-date=', '.org/', '|year=', '</ref>', '|title=', 'on ', '202', '\r\n', 'www.', 'in ', 'and ']
	l = ['{{', '}}', 'https://', 'of ', 'to', '<ref>', ', ', 'the ', '201', ']]', '[[', 'Singapore', 'url', 'the', 'an', 'on']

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
							k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 5]]), 2)
							bytes_ += l2[k]
							i += 5 + 5

	return bytes(bytes_)

decompressed = decompress(b)
file = open('wiki_x.txt', 'rb')
b = file.read()
file.close()
print(decompressed == b)
