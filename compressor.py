import zlib, bz2, lzma
file = open('wiki_x.txt', 'rb')
b = file.read()
file.close()

print('////', len(b))
print('zlib', len(zlib.compress(b, level=9)))
print(' bz2', len(bz2.compress(b, 9)))
print('lzma', len(lzma.compress(b, preset=9)))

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

	l2 = ['books.google.com/books?id=', ' |url-status=dead', ' |url-status=live', ' |url=https://', ' |url-access=', ' |url=http://', ' |newspaper=', '{{cite news ', ' |publisher=', '[[Category:', '<ref name="', ' |location=', ' |journal=', 'September ', ' |website=', ' |first2=', ' |author=', ' |first1=', 'December ', 'November ', 'February ', '|editor-', ' |pages=', ' |last1=', 'Malaysia', 'language', 'January ', 'national', 'October ', ' |first=', ' |page=', '[[File:', ' |isbn=', 'article', ' |work=', ' |year=', ' |last=', 'August ', 'which ', 'March ', 'April ', 'that ', 'June ', 'Times', 'July ', 'with ', 'times', 'world', '.html', '.gov.', 'first', 'was ', 'May ', 'Asia', 'asia', 'with', 'name', 'year', ' is ', 'port', 'by ', "'s ", 'its', ' a ']
	l1 = [' |archive-url=https://web.archive.org/web/', 'https://web.archive.org/web/', ' |archive-date=', ' |archive-url=', ' |access-date=', ' |url-status=', '<ref>{{cite ', 'singapore', '}}</ref>', ' |title=', ' |date=', 'http://', '</ref>', '.com/', '.org/', '<ref>', ' and ', 'The ', 'news', ' in ', 'www.', 'and ', 'gov', 'to ', 'an ', '200', ']] ', 'on ', '202', 'in ', '\r\n', '}}']
	l = ['Singapore', 'https://', ' the ', ' of ', 'the ', ' [[', 'of ', '201', 'the', '{{', ', ', 'of', '[[', ']]', 'is', 'in']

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
	k_ = 'afterletter'
	i = 0
	while i < n:
		c = b[i]

		# 000 - byte
		# 1aaaa - s1 bytes
		# 01aaaaa - s2 bytes
		# 0011 - l
		# 00100 - l1
		# 00101 - l2
		if k_ == 'afterletter':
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
					k_ = 'afterspace' if c == ord(' ') else 'afterletter'
				elif c in s2:
					bits += [0, 1]
					index = s2.index(c)
					bits += to_bits(index, 5)
					i += 1
				else:
					bits += [0, 0, 0]
					bits += to_bits(c, 8)
					i += 1
			else:
				t, k = matches[0]
				if t == 'l2':
					bits += [0, 0, 1, 0, 1]
					bits += to_bits(l2.index(k), 6)
					i += len(k)
				elif t == 'l1':
					bits += [0, 0, 1, 0, 0]
					bits += to_bits(l1.index(k), 5)
					i += len(k)
				else:
					bits += [0, 0, 1, 1]
					bits += to_bits(l.index(k), 4)
					i += len(k)
		else:
			s1 = b'|taoS2i[wsc Abpf'
			s2 = b"rnMTmlhedCJIP1F(DBNOEHgLR=GWuU{'"
			matches = L[c]
			matches = sorted(matches, key=lambda x:0 if x[0] == 'l2' else 1 if x[0] == 'l1' else 2)
			matches = [j for j in matches if b.startswith(j[1], i)]
			if len(matches) == 0:
				if c in s1:
					bits += [1]
					index = s1.index(c)
					bits += to_bits(index, 4)
					i += 1
					k_ = 'afterspace' if c == ord(' ') else 'afterletter'
				elif c in s2:
					bits += [0, 1]
					index = s2.index(c)
					bits += to_bits(index, 5)
					i += 1
					k_ = 'afterspace' if c == ord(' ') else 'afterletter'
				else:
					bits += [0, 0, 0]
					bits += to_bits(c, 8)
					i += 1
					k_ = 'afterspace' if c == ord(' ') else 'afterletter'
			else:
				t, k = matches[0]
				if t == 'l2':
					bits += [0, 0, 1, 0, 1]
					bits += to_bits(l2.index(k), 6)
					i += len(k)
					k_ = 'afterletter'
				elif t == 'l1':
					bits += [0, 0, 1, 0, 0]
					bits += to_bits(l1.index(k), 5)
					i += len(k)
					k_ = 'afterletter'
				else:
					bits += [0, 0, 1, 1]
					bits += to_bits(l.index(k), 4)
					i += len(k)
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

compressed = compress(b)
print('----', len(compressed))
print('---z', len(zlib.compress(compressed, level=9)))
print('---b', len(bz2.compress(compressed, 9)))
print('---l', len(lzma.compress(compressed, preset=9)))
file = open('wiki_singapore.bytes', 'wb')
file.write(compressed)
file.close()
