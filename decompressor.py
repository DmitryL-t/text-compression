names = ['Singapore', '2026 Iran war', 'Internet', 'Mahatma Gandhi', 'Constitution', 'Democracy', 'Vladimir Lenin', 'Law', 'Film', 'France']
file_list = []
for name in names:
	file = open(name + '.bytes', 'rb')
	b = file.read()
	file.close()
	file_list.append(b)

def ends_with_space_k(b):
	if b[-1] == ord(' '):
		return 'afterspace'
	else:
		return 'afterletter'

def list_startswith(lst, lst_, i):
	for lst1 in lst_:
		if lst[i:i + len(lst1)] == lst1:
			return lst1
	return None

def decompress(b):
	bits = []
	for i in b:
		bits += [int(_) for _ in bin(i)[2:].zfill(8)]
	L = int(''.join([str(_) for _ in bits[:3]]), 2)
	bits = bits[3:len(bits) - (8 - L - 3) % 8]

	bytes_ = bytearray()

	l2 = [' |url=http://www.', '<ref>{{Cite web', '{{cite web |title=', '{{cite web', ', the ', '<ref>{{cite web |title=', '<ref>{{cite web', '<ref>{{cite book', '          ', '      ', ' |url=https://www.', '<ref>{{cite news', '<ref>{{Cite news', 'million', ' |url-access=', '<!--', '<ref>{{Cite book', 'change', ' |author=', ' |newspaper=', 'color', 'rank', '{{Main|', 'asia', ' |first2=', '=== ', ' ===', ' |pages=', '&pg=', '|thumb|', '== ', ' ==', 'thumb', ' |location=', '[[File:', ' |url-status=dead', ' |first1=', 'times', '[[Category:', '.gov.', ' |last1=', 'and ', 'singapore', 'article', 'its', 'books.google.com/books?id=', ' |isbn=', 'world', 'national', 'gov', 'Singapore', ' |url=http://', ' |year=', '.html', ' |work=', ']], [[', ' |url-status=live', '{{cite news ', ' |website=', 'ese', ' |first=', 'year', '000', ' |last=']
	l1 = ['<ref name="', 'news', ' |url-status=', ', [[', 'port', ' |publisher=', ' |archive-url=https://web.archive.org/web/', ' |archive-url=', ' |archive-date=', ' is ', ' |access-date=', 'https://web.archive.org/web/', '<ref>{{cite ', 'http://', 'The ', "'s ", ' |date=', '202', ' |url=https://', '200', '201', ']], ', 'the', '.org/', '.com/', 'first', '}}</ref>', ' |title=', '<ref>', 'www.', ' a ', '</ref>']
	l = ['an ', 'https://', 'on ', ' in ', ']] ', '{{', '}}', ' and ', '\r\n', ' [[', ' of ', ']]', ' the ', ', ', 'is', 'in']

	l2 = [bytes(i, 'utf-8') for i in l2]
	l1 = [bytes(i, 'utf-8') for i in l1]
	l = [bytes(i, 'utf-8') for i in l]

	l2_ = ['{{cite web |title=', '{{cite web', ']], [[', "|language=", 'thumb', '==== ', '=== ', ']], ', ' ===', '&pg=', ', [[', '{{increase}}', '== ', ' ==', '|thumb|', 'decrease', 'color', '<!--', '-->', 'Britain', 'level', 'Japan', 'best', 'Malaysia', 'groups', 'increase', 'rank', 'change', 'known ', 'one of', 'area', 'second', 'group', 'Chin', '          ', 'media', '|editor-', 'South', '        ', 'Asia', '|journal=', 'language', 'public', 'is the ', '|page=', 'who ', 'year', 'nation', 'Times', 'who', 'includ', 'September ', 'world', 'December ', 'their', 'November ', 'also ', 'over', 'May ', '|url-status=dead', 'have', 'part', 'August ', 'first']
	l1_ = ['June ', 'its', 'January ', 'has ', 'also', 'April ', '}}</ref>', 'October ', 'per', 'February ', 'July ', 'which ', '|url=http://', 'and the ', 'March ', '200', 'from ', 'from', 'news', '|last=', '/en/', 'Singapore', 'The ', 'with ', '|archive-url=https://web.archive.org/web/', 'name', 'was ', 'that ', 'with', 'is ', 'on ', 'by ']
	l_ = ['is', '|date=', 'History', 'of the ', '201', '202', 'a ', 'to ', 'in ', 'and ', 'in', '[[', 'of ', 'of', 'the ', 'the']

	l2_ = [bytes(i, 'utf-8') for i in l2_]
	l1_ = [bytes(i, 'utf-8') for i in l1_]
	l_ = [bytes(i, 'utf-8') for i in l_]

	lst_ = [[1], [0, 1], [0, 0, 0], [0, 0, 1, 1], [0, 0, 1, 0, 0], [0, 0, 1, 0, 1]]

	k_ = 'afterletter'
	n = len(bits)
	i = 0
	while i < n:
		if k_ == 'afterletter':
			s1 = b' eisatrnolcdugm-'
			s2 = b"ph1/0by2.fwv=53|49687SAkTCPMI,'B"
			lst = list_startswith(bits, lst_, i)
			if lst == [1]:
				index = int(''.join([str(_) for _ in bits[i + 1:i + 1 + 4]]), 2)
				x = s1[index]
				bytes_.append(x)
				i += 1 + 4
				k_ = 'afterspace' if x == ord(' ') else 'afterletter'
			elif lst == [0, 1]:
				index = int(''.join([str(_) for _ in bits[i + 2:i + 2 + 5]]), 2)
				x = s2[index]
				bytes_.append(x)
				i += 2 + 5
				k_ = 'afterspace' if x == ord(' ') else 'afterletter'
			elif lst == [0, 0, 0]:
				k = int(''.join([str(_) for _ in bits[i + 3:i + 3 + 4]]), 2)
				bytes_ += l[k]
				i += 3 + 4
				k_ = ends_with_space_k(l[k])		
			elif lst == [0, 0, 1, 1]:
				k = int(''.join([str(_) for _ in bits[i + 4:i + 4 + 5]]), 2)
				bytes_ += l1[k]
				i += 4 + 5
				k_ = ends_with_space_k(l1[k])
			elif lst == [0, 0, 1, 0, 0]:
				x = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 8]]), 2)
				bytes_.append(x)
				i += 5 + 8
				k_ = 'afterspace' if x == ord(' ') else 'afterletter'
			else:
				k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 6]]), 2)
				bytes_ += l2[k]
				i += 5 + 6
				k_ = ends_with_space_k(l2[k])
		else:
			s1 = b'|taoS2i[wsc Abpf'
			s2 = b"rnMTmlhedCJIP1F(DBNOEHgLR=GWuU{'"
			lst = list_startswith(bits, lst_, i)
			if lst == [1]:
				index = int(''.join([str(_) for _ in bits[i + 1:i + 1 + 5]]), 2)
				x = s2[index]
				bytes_.append(x)
				i += 1 + 5
				k_ = 'afterspace' if x == ord(' ') else 'afterletter'
			elif lst == [0, 1]:
				index = int(''.join([str(_) for _ in bits[i + 2:i + 2 + 4]]), 2)
				x = s1[index]
				bytes_.append(x)
				i += 2 + 4
				k_ = 'afterspace' if x == ord(' ') else 'afterletter'
			elif lst == [0, 0, 0]:
				k = int(''.join([str(_) for _ in bits[i + 3:i + 3 + 4]]), 2)
				bytes_ += l_[k]
				i += 3 + 4
				k_ = ends_with_space_k(l_[k])
			elif lst == [0, 0, 1, 1]:
				k = int(''.join([str(_) for _ in bits[i + 4:i + 4 + 5]]), 2)
				bytes_ += l1_[k]
				i += 4 + 5
				k_ = ends_with_space_k(l1_[k])
			elif lst == [0, 0, 1, 0, 0]:
				k = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 6]]), 2)
				bytes_ += l2_[k]
				i += 5 + 6
				k_ = ends_with_space_k(l2_[k])
			else:
				x = int(''.join([str(_) for _ in bits[i + 5:i + 5 + 8]]), 2)
				bytes_.append(x)
				i += 5 + 8
				k_ = 'afterspace' if x == ord(' ') else 'afterletter'

	return bytes(bytes_)

decompressed_files = []
for i in range(10):
	b = file_list[i]
	decompressed_files.append(decompress(b))


for i in range(10):
	name = names[i]
	file = open(name + '.txt', 'rb')
	b = file.read()
	file.close()
	print(decompressed_files[i] == b)
