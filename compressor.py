import zlib, bz2, lzma
names = ['Singapore', '2026 Iran war', 'Internet', 'Mahatma Gandhi', 'Constitution', 'Democracy', 'Vladimir Lenin', 'Law', 'Film', 'France']
file_list = []
for name in names:
	file = open(name + '.txt', 'rb')
	b = file.read()
	file.close()
	file_list.append(b)

wiki_len = 0
zlib_len = 0
bz2_len = 0
lzma_len = 0
for b in file_list:
	wiki_len += len(b)
	zlib_len += len(zlib.compress(b, level=9))
	bz2_len += len(bz2.compress(b, 9))
	lzma_len += len(lzma.compress(b, preset=9))

print('////', wiki_len)
print('zlib', zlib_len)
print(' bz2', bz2_len)
print('lzma', lzma_len)

def to_bits(i, N=8):
	return [int(i) for i in bin(i)[2:].zfill(N)]

def find_starting_string(b1, lst, x):
	for b in lst:
		if b1.startswith(b, x):
			return b
	return None

def compress(b):
	bits = []
	n = len(b)
	flag = 0
	F = 0

	l2 = [' |url=http://www.', '<ref>{{Cite web', '{{cite web |title=', '{{cite web', ', the ', '<ref>{{cite web |title=', '<ref>{{cite web', '<ref>{{cite book', '          ', '      ', ' |url=https://www.', '<ref>{{cite news', '<ref>{{Cite news', 'million', ' |url-access=', '<!--', '<ref>{{Cite book', 'change', ' |author=', ' |newspaper=', 'color', 'rank', '{{Main|', 'asia', ' |first2=', '=== ', ' ===', ' |pages=', '&pg=', '|thumb|', '== ', ' ==', 'thumb', ' |location=', '[[File:', ' |url-status=dead', ' |first1=', 'times', '[[Category:', '.gov.', ' |last1=', 'and ', 'singapore', 'article', 'its', 'books.google.com/books?id=', ' |isbn=', 'world', 'national', 'gov', 'Singapore', ' |url=http://', ' |year=', '.html', ' |work=', ']], [[', ' |url-status=live', '{{cite news ', ' |website=', 'ese', ' |first=', 'year', '000', ' |last=']
	l1 = ['<ref name="', 'news', ' |url-status=', ', [[', 'port', ' |publisher=', ' |archive-url=https://web.archive.org/web/', ' |archive-url=', ' |archive-date=', ' is ', ' |access-date=', 'https://web.archive.org/web/', '<ref>{{cite ', 'http://', 'The ', "'s ", ' |date=', '202', ' |url=https://', '200', '201', ']], ', 'the', '.org/', '.com/', 'first', '}}</ref>', ' |title=', '<ref>', 'www.', ' a ', '</ref>']
	l = ['an ', 'https://', 'on ', ' in ', ']] ', '{{', '}}', ' and ', '\r\n', ' [[', ' of ', ']]', ' the ', ', ', 'is', 'in']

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

	l2_ = ['{{cite web |title=', '{{cite web', ']], [[', "|language=", 'thumb', '==== ', '=== ', ']], ', ' ===', '&pg=', ', [[', '{{increase}}', '== ', ' ==', '|thumb|', 'decrease', 'color', '<!--', '-->', 'Britain', 'level', 'Japan', 'best', 'Malaysia', 'groups', 'increase', 'rank', 'change', 'known ', 'one of', 'area', 'second', 'group', 'Chin', '          ', 'media', '|editor-', 'South', '        ', 'Asia', '|journal=', 'language', 'public', 'is the ', '|page=', 'who ', 'year', 'nation', 'Times', 'who', 'includ', 'September ', 'world', 'December ', 'their', 'November ', 'also ', 'over', 'May ', '|url-status=dead', 'have', 'part', 'August ', 'first']
	l1_ = ['June ', 'its', 'January ', 'has ', 'also', 'April ', '}}</ref>', 'October ', 'per', 'February ', 'July ', 'which ', '|url=http://', 'and the ', 'March ', '200', 'from ', 'from', 'news', '|last=', '/en/', 'Singapore', 'The ', 'with ', '|archive-url=https://web.archive.org/web/', 'name', 'was ', 'that ', 'with', 'is ', 'on ', 'by ']
	l_ = ['is', '|date=', 'History', 'of the ', '201', '202', 'a ', 'to ', 'in ', 'and ', 'in', '[[', 'of ', 'of', 'the ', 'the']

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

compress_len = 0
zlib_compress_len = 0
bz2_compress_len = 0
lzma_compress_len = 0
for i in range(10):
	b = file_list[i]
	compressed = compress(b)
	file = open(names[i] + '.bytes', 'wb')
	file.write(compressed)
	file.close()
	compress_len += len(compressed)
	zlib_compress_len += len(zlib.compress(compressed, level=9))
	bz2_compress_len += len(bz2.compress(compressed, 9))
	lzma_compress_len += len(lzma.compress(compressed, preset=9))

print('----', compress_len)
print('---z', zlib_compress_len)
print('---b', bz2_compress_len)
print('---l', lzma_compress_len)
