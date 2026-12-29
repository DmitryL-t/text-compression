import random

names = ['Singapore', '2026 Iran war', 'Internet', 'Mahatma Gandhi', 'Constitution', 'Democracy', 'Vladimir Lenin', 'Law', 'Film', 'France']
file_list = []
for name in names:
	file = open(name + '.txt', 'rb')
	b = file.read()
	file.close()
	file_list.append(b)

def to_bits(i, N=8):
	return [int(i) for i in bin(i)[2:].zfill(N)]

def find_starting_string(b1, lst, x):
	for b in lst:
		if b1.startswith(b, x):
			return b
	return None

def compress(b, lst):
	bits = []
	n = len(b)
	flag = 0
	F = 0

	l2, l1, l = lst[:3]
	l2 = [bytes(i, 'utf-8') for i in l2]
	l1 = [bytes(i, 'utf-8') for i in l1]
	l = [bytes(i, 'utf-8') for i in l]

	L_ = []
	for i in l2:
		L_.append(('l2', i))
	for i in l1:
		L_.append(('l1', i))
	for i in l:
		L_.append(('l', i))
	L = [[] for _ in range(256)]
	for j, k in L_:
		byte = k[0]
		L[byte].append((j, k))

	l2_, l1_, l_ = lst[3:6]
	l2_ = [bytes(i, 'utf-8') for i in l2_]
	l1_ = [bytes(i, 'utf-8') for i in l1_]
	l_ = [bytes(i, 'utf-8') for i in l_]
	L_ = []
	for i in l2_:
		L_.append(('l2', i))
	for i in l1_:
		L_.append(('l1', i))
	for i in l_:
		L_.append(('l', i))
	L1 = [[] for _ in range(256)]
	for j, k in L_:
		byte = k[0]
		L1[byte].append((j, k))
	k_ = 'afterletter'
	i = 0
	while i < n:
		c = b[i]
		if k_ == 'afterletter':
			# 1 - s1
			# 01 - s2
			# 000 - l
			# 0011 - l1
			# 00100 - b
			# 00101 - l2
			s1 = b' eisatrnolcdugm-'
			s2 = b"ph1/0by2.fwv=53|49687SAkTCPMI,'B"

			matches = L[c]
			matches = sorted(matches, key=lambda x:0 if x[0] == 'l2' else 1 if x[0] == 'l1' else 2)
			matches = [j for j in matches if b.startswith(j[1], i)]
			if len(matches) == 0:
				if c in s1:
					bits += [1]
					index = s1.index(c)
					bits += to_bits(index, 4)
					i += 1
				elif c in s2:
					bits += [0, 1]
					index = s2.index(c)
					bits += to_bits(index, 5)
					i += 1
				else:
					bits += [0, 0, 1, 0, 0]
					bits += to_bits(c, 8)
					i += 1
				k_ = 'afterspace' if c == ord(' ') else 'afterletter'
			else:
				t, k = matches[0]
				if t == 'l2':
					bits += [0, 0, 1, 0, 1]
					bits += to_bits(l2.index(k), 6)
					i += len(k)
				elif t == 'l1':
					bits += [0, 0, 1, 1]
					bits += to_bits(l1.index(k), 5)
					i += len(k)
				else:
					bits += [0, 0, 0]
					bits += to_bits(l.index(k), 4)
					i += len(k)
				if k[-1] == ord(' '):
					k_ = 'afterspace'
				else:
					k_ = 'afterletter'
		else:
			# 1 - s2
			# 01 - s1
			# 000 - l
			# 0011 - l1
			# 00100 - l2
			# 00101 - b
			s1 = b'|taoS2i[wsc Abpf'
			s2 = b"rnMTmlhedCJIP1F(DBNOEHgLR=GWuU{'"
			matches = L1[c]
			matches = sorted(matches, key=lambda x:0 if x[0] == 'l2' else 1 if x[0] == 'l1' else 2)
			matches = [j for j in matches if b.startswith(j[1], i)]
			if len(matches) == 0:
				if c in s1:
					bits += [0, 1]
					index = s1.index(c)
					bits += to_bits(index, 4)
					i += 1
				elif c in s2:
					bits += [1]
					index = s2.index(c)
					bits += to_bits(index, 5)
					i += 1
				else:
					bits += [0, 0, 1, 0, 1]
					bits += to_bits(c, 8)
					i += 1
				k_ = 'afterspace' if c == ord(' ') else 'afterletter'
			else:
				t, k = matches[0]
				if t == 'l2':
					bits += [0, 0, 1, 0, 0]
					bits += to_bits(l2_.index(k), 6)
					i += len(k)
					k_ = 'afterletter'
				elif t == 'l1':
					bits += [0, 0, 1, 1]
					bits += to_bits(l1_.index(k), 5)
					i += len(k)
					k_ = 'afterletter'
				else:
					bits += [0, 0, 0]
					bits += to_bits(l_.index(k), 4)
					i += len(k)
					k_ = 'afterletter'
				if k[-1] == ord(' '):
					k_ = 'afterspace'
				else:
					k_ = 'afterletter'
	x = len(bits)
	L = x % 8
	bits = to_bits(L, 3) + bits
	# (8 - L - 3) % 8
	while len(bits) % 8 != 0:
		bits.append(0)
	bytes_ = []
	for i in range(len(bits) // 8):
		l = [str(_) for _ in bits[8 * i:8 * i + 8]]
		bytes_.append(int(''.join(l), 2))
	return bytes(bytes_)


l2 = ['books.google.com/books?id=', '|url-status=live}}</ref>', '<ref>{{cite web |title=', '<ref>{{cite journal', '{{cite web |title=', ' |url=https://www.', ' |url-status=dead ', ' |url-status=live', ' |url=http://www.', '<ref>{{Cite news ', '<ref>{{cite book', '<ref>{{cite news', '<ref>{{Cite book', ' {{cite journal', '<ref>{{Cite web', '<ref>{{cite web', ' |url=https://', 'archive-url= ', ' |url-access=', '|url-status=', ' |newspaper=', '<ref>{{cite ', 'url=http://', '{{cite news', ' |location=', '[[Category:', '{{cite web ', ' |first1=', ' |first2=', 'Singapore', 'ingapore', ' million', ' |author', ' |pages=', ' |last1=', '}}</ref>', '{{Main|', '|thumb|', '[[File:', ' |work=', ', the ', '      ', ' from ', ']], [[', 'ticle', 'llion', 'color', ' its ', '.htm', 'orld', 'tion', ' ===', '&pg=', ' gov', 'sia', 'nd ', '===', 'mes', ' [[', ' ==', 'ese', '000', '==', 'ov']
l1 = ['|archive-url=https://web.archive.org/web/', 'https://web.archive.org/web/', ' |archive-date=', ' |access-date=', ' |publisher=', '<ref name="', ' |website=', ' |first=', ' |title=', 'https://', 'http://', ' |isbn=', '</ref>', '|last', 'date=', '.org/', '.com/', 'first', '<ref>', 'port', ' is ', 'The ', ']], ', 'www.', "'s ", '201', ' a ', 'ar', '20', 'ws', '00', 'he']
l = [' |year=', ' and ', ' the ', ' in ', ' of ', ']] ', 'on', 'an', '[[', '{{', '}}', '\r\n', ']]', ', ', 'is', 'in']

l2_ = ['|archive-url=https://web.archive.org/web/', '{{cite web |title=', '|url-status=dead', '{{increase}}', '|url=http://', '{{cite web', '|language=', '          ', 'September ', '|journal=', 'November ', 'decrease', 'Malaysia', 'increase', '|editor-', 'language', 'and the ', '       ', '|thumb|', 'English', 'Britain', 'is the ', 'capital', ']], [[', 'based ', 'groups', 'change', 'known ', 'second', 'public', 'nation', 'includ', 'thumb', 'years', 'color', 'level', 'Japan', 'group', 'South', 'Times', 'media', 'their', 'also ', 'from ', '/en/', 'also', '=== ', ']], ', ' ===', '&pg=', ', [[', '<!--', 'rank', 'area', 'Chin', 'Asia', 'who ', 'year', 'over', 'May ', 'part', '== ', ' ==', 'who']
l1_ = ['December ', 'February ', 'January ', '}}</ref>', 'October ', 'August ', 'History', 'of the ', 'one of', 'April ', 'which ', 'March ', '|last=', '|date=', '|page=', 'first', 'with ', 'July ', 'world', 'has ', 'from', 'news', 'name', 'was ', 'with', 'its', 'per', '200', 'is ', 'on ', 'by ', 'is']
l_ = ['June ', 'that ', 'have', 'The ', 'and ', 'the ', '201', '202', 'to ', 'in ', 'of ', 'the', 'a ', 'in', '[[', 'of']

lst = [l2, l1, l, l2_, l1_, l_]

def r(lst):
	s = 0
	for b in file_list:
		s += len(compress(b, lst))
	return s

k = r(lst)
print(k)

for i in range(100):
	lst1 = [i[:] for i in lst]
	a, b = random.choice([(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)])
	x, y = random.randint(0, len(lst1[a]) - 1), random.randint(0, len(lst1[b]) - 1)
	lst1[a][x], lst1[b][y] = lst1[b][y], lst1[a][x]

	lst1 = [sorted(i, key=len, reverse=True) for i in lst1]
	k1 = r(lst1)
	if k1 < k:
		print(lst1, k1)
		print('+', k - k1)
		lst = lst1
		k = k1


for i in range(3):
	for j in range(len(lst[i])):
		lst1 = [_[:] for _ in lst]
		lst1[i][j] += ' '
		lst1 = [sorted(_, key=len, reverse=True) for _ in lst1]
		k1 = r(lst1)
		if k1 < k:
			print(lst1, k1)
			print('+', k - k1)
			lst = lst1
			k = k1
		else:
			lst1 = [_[:] for _ in lst]
			lst1[i][j] = ' ' + lst1[i][j]
			lst1 = [sorted(_, key=len, reverse=True) for _ in lst1]
			k1 = r(lst1)
			if k1 < k:
				print(lst1, k1)
				print('+', k - k1)
				lst = lst1
				k = k1
			else:
				lst1 = [_[:] for _ in lst]
				if len(lst1[i][j]) >= 1:
					lst1[i][j] = lst1[i][j][1:]
				lst1 = [sorted(_, key=len, reverse=True) for _ in lst1]
				k1 = r(lst1)
				if k1 < k:
					print(lst1, k1)
					print('+', k - k1)
					lst = lst1
					k = k1
				elif len(lst1[i][j]) >= 1:
					lst1 = [_[:] for _ in lst]
					lst1[i][j] = lst1[i][j][:-1]
					lst1 = [sorted(_, key=len, reverse=True) for _ in lst1]
					k1 = r(lst1)
					if k1 < k:
						print(lst1, k1)
						print('+', k - k1)
						lst = lst1
						k = k1
print(f'''
\tl2 = {lst[0]}
\tl1 = {lst[1]}
\tl = {lst[2]}

\tl2_ = {lst[3]}
\tl1_ = {lst[4]}
\tl_ = {lst[5]}
''')
