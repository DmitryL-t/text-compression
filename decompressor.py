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

	l2 = ['{{cite journal ', ' |url-access=', '[[Category:', '\n{{Main|', 'official', ' |last2=', ' |first2=', ' |page=', ' |editor-', '[[File:', ' |newspaper=', 'books.google.com/books?id=', ' |first1=', ' |last1=', 'rank', 'Malaysia', 'which ', 'that ', ' |isbn=', 'December ', 'March ', 'language', 'June ', 'January ', 'September ', 'article', '199', '\n| ', 'April ', ' |work=', '196', 'was ', 'Times', 'has', 'November ', ' |year=', ' |website=', 'national', 'May ', 'his', 'October ', 'July ', ' = ', ' |last=', 'August ', 'Asia', 'asia', '<ref name="', ' |location=', 'February ', 'by ', 'world', '.html', ' |url-status=dead', '{{cite news ', 'year', ' |url-status=live', 'by', ' |first', ' |last', ' |url=http://', "'s ", 'port', 'first']
	l1 = ['its', ' |url=https://', ' |publisher=', ' |date=', '. ', 'no', ' |url-status=', 'The ', 'singapore', ' |archive-url=', ' |archive-date=', 'https://web.archive.org/web/', 'to ', '.com/', 'an ', '<ref>{{cite ', '200', ' |access-date=', 'http://', 'news', '.org/', '<ref>', '}}</ref>', '</ref>', ']] ', ' |title=', 'on ', '202', '\r\n', 'www.', 'in ', 'and ']
	l = ['}}', '{{', 'https://', ' [[', 'of ', 'to', ', ', 'the ', '201', 'of', ']]', '[[', 'Singapore', 'url', 'is', 'in']

	l2 = [bytes(i, 'utf-8') for i in l2]
	l1 = [bytes(i, 'utf-8') for i in l1]
	l = [bytes(i, 'utf-8') for i in l]
	s1 = b' eisatrnolcdugm-'
	s2 = b"ph1/0by2.fwv=53|49687SAkTCPMI,'B"

	n = len(bits)
	i = 0
	while i < n:
		f1 = bits[i]
		if f1 == 1:
			index = int(''.join([str(_) for _ in bits[i + 1:i + 1 + 4]]), 2)
			x = s1[index]
			bytes_.append(x)
			i += 1 + 4
		else:
			f2 = bits[i + 1]
			if f2 == 1:
				index = int(''.join([str(_) for _ in bits[i + 2:i + 2 + 5]]), 2)
				x = s2[index]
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
							k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 6]]), 2)
							bytes_ += l2[k]
							i += 5 + 6

	return bytes(bytes_)

decompressed = decompress(b)
file = open('wiki_x.txt', 'rb')
b = file.read()
file.close()
print(decompressed == b)
