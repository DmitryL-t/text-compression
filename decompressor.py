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

	l2 = ['|archive-url=https://web.archive.org/web/', 'https://web.archive.org/web/', '|url-status=live}}</ref>', '<ref>{{cite web |title=', '<ref>{{cite journal', '{{cite web |title=', ' |url-status=dead ', '|url=https://www.', ' |url-status=live', '|url=http://www.', '<ref>{{Cite news', '<ref>{{cite book', '<ref>{{cite news', '<ref>{{Cite book', '<ref>{{Cite web', '<ref>{{cite web', '{{cite journal', ' |url-access=', 'archive-url=', ' |newspaper=', '<ref>{{cite ', 'url-status=', 'url=http://', '{{cite news', ' |location=', '[[Category:', '{{cite web', ' |first1=', ' |first2=', ' |first=', ' million', ' |author', '}}</ref>', ' |pages=', ' |isbn=', '{{Main|', '[[File:', ' |work=', ', the ', '      ', '</ref>', ' its ', 'other', 'ticle', 'llion', 'color', '.org/', '|last', '<ref>', 'orld', '" />', '.htm', ' ===', '&pg=', ' gov', 'sia', 'nd ', '===', 'mes', ' a ', ' ==', 'ese', '000', '==']
	l1 = ['books.google.com/books?id=', ' |archive-date=', ' |access-date=', ' |url=https://', ' |publisher=', '<ref name="', ' |website=', 'https://', ' |last1=', '|thumb|', 'http://', ' |year=', ' from ', ']], [[', 'date=', '.com/', 'first', 'www.', 'port', ' is ', 'The ', ']], ', ' in ', ' [[', "'s ", '201', '{{', 'ov', '[[', '20', 'ws', '00']
	l = [' |title=', ' and ', ' the ', ' of ', 'tion', ']] ', 'he', 'ar', 'on', 'an', '}}', '\r\n', ']]', ', ', 'is', 'in']

	l2 = [bytes(i, 'utf-8') for i in l2]
	l1 = [bytes(i, 'utf-8') for i in l1]
	l = [bytes(i, 'utf-8') for i in l]

	l2_ = ['{{cite web |title=', '|url-status=dead', '{{increase}}', '|url=http://', '{{cite web', '|language=', '          ', 'September ', '|journal=', 'December ', 'decrease', 'increase', '|editor-', 'language', 'and the ', 'of the ', '       ', '|thumb|', 'English', 'Britain', 'is the ', 'capital', 'one of', '|page=', ']], [[', 'based ', 'groups', 'change', 'known ', 'second', 'public', 'thumb', 'years', 'color', 'level', 'Japan', 'group', 'South', 'Times', 'media', 'also ', 'from ', 'from', '/en/', 'also', '=== ', ']], ', ' ===', '&pg=', ', [[', '<!--', 'rank', 'area', 'Chin', 'news', 'who ', 'year', 'over', 'May ', 'has ', 'its', '== ', ' ==', 'who']
	l1_ = ['|archive-url=https://web.archive.org/web/', 'November ', 'February ', 'January ', 'October ', '}}</ref>', 'August ', 'History', 'nation', 'April ', 'March ', 'includ', '|date=', '|last=', 'their', 'first', 'June ', 'with ', 'July ', 'world', 'Asia', 'name', 'with', 'part', 'have', 'of ', '200', 'per', 'is ', 'on ', 'of', 'is']
	l_ = ['which ', 'that ', 'The ', 'and ', 'the ', 'was ', 'by ', 'in ', '202', '201', 'to ', 'the', "''", 'a ', 'in', '[[']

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
