file = open('wiki_singapore.bytes', 'rb')
b = file.read()
file.close()

def ends_with_space_k(b):
	if b[-1] == ord(' '):
		return 'afterspace'
	else:
		return 'afterletter'

def decompress(b):
	bits = []
	for i in b:
		bits += [int(_) for _ in bin(i)[2:].zfill(8)]
	L = int(''.join([str(_) for _ in bits[:3]]), 2)
	bits = bits[3:len(bits) - (8 - L - 3) % 8]

	bytes_ = bytearray()

	l2 = [' |url-access=', '[[Category:', ' |first2=', '.gov.', '[[File:', ' |pages=', ' |newspaper=', 'books.google.com/books?id=', ' |first1=', ' |last1=', ' |isbn=', 'article', 'world', 'national', ' |work=', 'and ', ' |year=', ' |website=', ' |first=', ' |last=', '<ref name="', 'asia', 'year', 'times', ' |location=', '.html', ' |url-status=dead', '{{cite news ', ' |url-status=live', ' is ', ' |url=http://', 'The ']
	l1 = ['its', '202', "'s ", 'port', 'first', '200', 'news', ' |author=', 'the', ' a ', ' |url=https://', ' |publisher=', 'gov', ' |date=', ' |url-status=', 'singapore', ' |archive-url=https://web.archive.org/web/', ' |archive-url=', ' |archive-date=', 'https://web.archive.org/web/', 'an ', '.com/', '<ref>{{cite ', ' |access-date=', 'http://', '201', 'Singapore', '.org/', 'on ', '<ref>', '}}</ref>', '</ref>']
	l = [']] ', ' |title=', ' in ', ' and ', '\r\n', 'www.', '{{', '}}', 'https://', ' [[', ' of ', ', ', ' the ', ']]', 'is', 'in']

	l2 = [bytes(i, 'utf-8') for i in l2]
	l1 = [bytes(i, 'utf-8') for i in l1]
	l = [bytes(i, 'utf-8') for i in l]

	l2_ = ['Japan', 'media', 'September ', '|journal=', 'December ', 'is the ', 'their', '|editor-', 'Malaysia', 'language', 'and the ', 'January ', 'best', 'second', '|page=', 'nation', 'which ', 'have', 'March ', 'April ', 'level', 'first', 'that ', 'world', 'June ', 'from ', 'year', 'also', 'has ', 'Asia', 'from', 'its']
	l1_ = ['|url-status=dead', 'one of', '|url=https://', '|url=http://', '|url-status=', 'over', 'includ', 'November ', 'South', 'February ', 'October ', 'part', 'Chin', 'of the ', 'known ', '|last=', '|date=', 'Times', 'July ', 'with ', 'was ', 'May ', 'The ', 'with', 'name', 'news', 'on ', 'by ', '200', 'is ', 'is', 'a ']
	l_ = ['|archive-url=https://web.archive.org/web/', 'August ', 'public', 'per', 'Singapore', 'and ', 'the ', 'to ', '202', 'in ', '201', 'of ', 'the', 'in', '[[', 'of']

	l2_ = [bytes(i, 'utf-8') for i in l2_]
	l1_ = [bytes(i, 'utf-8') for i in l1_]
	l_ = [bytes(i, 'utf-8') for i in l_]

	k_ = 'afterletter'
	n = len(bits)
	i = 0
	while i < n:
		if k_ == 'afterletter':
			s1 = b' eisatrnolcdugm-'
			s2 = b"ph1/0by2.fwv=53|49687SAkTCPMI,'B"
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
						k = int(''.join([str(_) for _ in bits[i + 3:i + 3 + 4]]), 2)
						if k_ == 'afterletter':
							b_ = l[k]
						else:
							b_ = l_[k]
						bytes_ += b_
						i += 3 + 4
						k_ = ends_with_space_k(b_)		
					else:
						f4 = bits[i + 3]
						if f4 == 1:
							k = int(''.join([str(_) for _ in bits[i + 4:i + 4 + 5]]), 2)
							if k_ == 'afterletter':
								b_ = l1[k]
							else:
								b_ = l1_[k]
							bytes_ += b_
							i += 4 + 5
							k_ = ends_with_space_k(b_)
						else:
							f5 = bits[i + 4]
							if f5 == 0:
								x = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 8]]), 2)
								bytes_.append(x)
								i += 5 + 8
								k_ = 'afterspace' if x == ord(' ') else 'afterletter'
							else:
								k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 5]]), 2)
								if k_ == 'afterletter':
									b_ = l2[k]
								else:
									b_ = l2_[k]
								bytes_ += b_
								i += 5 + 5
								k_ = ends_with_space_k(b_)
		else:
			s1 = b'|taoS2i[wsc Abpf'
			s2 = b"rnMTmlhedCJIP1F(DBNOEHgLR=GWuU{'"
			f1 = bits[i]
			if f1 == 1:
				index = int(''.join([str(_) for _ in bits[i + 1:i + 1 + 5]]), 2)
				x = s2[index]
				bytes_.append(x)
				i += 1 + 5
				k_ = 'afterspace' if x == ord(' ') else 'afterletter'
			else:
				f2 = bits[i + 1]
				if f2 == 1:
					index = int(''.join([str(_) for _ in bits[i + 2:i + 2 + 4]]), 2)
					x = s1[index]
					bytes_.append(x)
					i += 2 + 4
					k_ = 'afterspace' if x == ord(' ') else 'afterletter'
				else:
					f3 = bits[i + 2]
					if f3 == 0:
						k = int(''.join([str(_) for _ in bits[i + 3:i + 3 + 4]]), 2)
						if k_ == 'afterletter':
							b_ = l[k]
						else:
							b_ = l_[k]
						bytes_ += b_
						i += 3 + 4
						k_ = ends_with_space_k(b_)
					else:
						f4 = bits[i + 3]
						if f4 == 1:
							k = int(''.join([str(_) for _ in bits[i + 4:i + 4 + 5]]), 2)
							if k_ == 'afterletter':
								b_ = l1[k]
							else:
								b_ = l1_[k]
							bytes_ += b_
							i += 4 + 5
							k_ = ends_with_space_k(b_)
						else:
							f5 = bits[i + 4]
							if f5 == 0:
								k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 5]]), 2)
								if k_ == 'afterletter':
									b_ = l2[k]
								else:
									b_ = l2_[k]
								bytes_ += b_
								i += 5 + 5
								k_ = ends_with_space_k(b_)
							else:
								x = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 8]]), 2)
								bytes_.append(x)
								i += 5 + 8
								k_ = 'afterspace' if x == ord(' ') else 'afterletter'

	return bytes(bytes_)

decompressed = decompress(b)
file = open('wiki_x.txt', 'rb')
b = file.read()
file.close()
print(decompressed == b)
