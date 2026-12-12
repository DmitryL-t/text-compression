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

	l2 = ['books.google.com/books?id=', ' |url-status=dead', ' |url-status=live', ' |url=https://', ' |url-access=', ' |url=http://', ' |newspaper=', '{{cite news ', ' |publisher=', '[[Category:', '<ref name="', ' |location=', ' |journal=', 'September ', ' |website=', ' |first2=', ' |author=', ' |first1=', 'December ', 'November ', 'February ', '|editor-', ' |pages=', ' |last1=', 'Malaysia', 'language', 'January ', 'national', 'October ', ' |first=', ' |page=', '[[File:', ' |isbn=', 'article', ' |work=', ' |year=', ' |last=', 'August ', 'which ', 'March ', 'April ', 'that ', 'June ', 'Times', 'July ', 'with ', 'times', 'world', '.html', '.gov.', 'first', 'was ', 'May ', 'Asia', 'asia', 'with', 'name', 'year', ' is ', 'port', 'by ', "'s ", 'its', ' a ']
	l1 = [' |archive-url=https://web.archive.org/web/', 'https://web.archive.org/web/', ' |archive-date=', ' |archive-url=', ' |access-date=', ' |url-status=', '<ref>{{cite ', 'singapore', '}}</ref>', ' |title=', ' |date=', 'http://', '</ref>', '.com/', '.org/', '<ref>', ' and ', 'The ', 'news', ' in ', 'www.', 'and ', 'gov', 'to ', 'an ', '200', ']] ', 'on ', '202', 'in ', '\r\n', '}}']
	l = ['Singapore', 'https://', ' the ', ' of ', 'the ', ' [[', 'of ', '201', 'the', '{{', ', ', 'of', '[[', ']]', 'is', 'in']

	l2 = [bytes(i, 'utf-8') for i in l2]
	l1 = [bytes(i, 'utf-8') for i in l1]
	l = [bytes(i, 'utf-8') for i in l]

	k_ = 'afterletter'
	n = len(bits)
	i = 0
	while i < n:
		if k_ == 'afterletter':
			s1 = b' eisatrnolcdugm-'
			s2 = b"ph1/0by2.fwv=53|49687SAkTCPMI,'B"
		else:
			s1 = b' 1ABISacehiprst|'
			s2 = b"',-./023456789=CMPTbdfgklmnouvwy"
		f1 = bits[i]
		if f1 == 1:
			index = int(''.join([str(_) for _ in bits[i + 1:i + 1 + 4]]), 2)
			x = s1[index]
			bytes_.append(x)
			i += 1 + 4
			k_ = 'afterspace' if x == ord(' ') else 'afterletter'
		else:
			f2 = bits[i + 1]
			if f2 == 1:
				index = int(''.join([str(_) for _ in bits[i + 2:i + 2 + 5]]), 2)
				x = s2[index]
				bytes_.append(x)
				i += 2 + 5
				k_ = 'afterspace' if x == ord(' ') else 'afterletter'
			else:
				f3 = bits[i + 2]
				if f3 == 0:
					x = int(''.join([str(_) for _ in bits[i + 3:i + 3 + 8]]), 2)
					bytes_.append(x)
					i += 3 + 8
					k_ = 'afterspace' if x == ord(' ') else 'afterletter'
				else:
					f4 = bits[i + 3]
					if f4 == 1:
						k = int(''.join([str(_) for _ in bits[i + 4:i + 4 + 4]]), 2)
						bytes_ += l[k]
						i += 4 + 4
						k_ = 'afterletter'
					else:
						f5 = bits[i + 4]
						if f5 == 0:
							k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 5]]), 2)
							bytes_ += l1[k]
							i += 5 + 5
							k_ = 'afterletter'
						else:
							k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 6]]), 2)
							bytes_ += l2[k]
							i += 5 + 6
							k_ = 'afterletter'

	return bytes(bytes_)

decompressed = decompress(b)
file = open('wiki_x.txt', 'rb')
b = file.read()
file.close()
print(decompressed == b)
