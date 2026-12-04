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

	l2 = ['|page=', '|newspaper=', 'books.google.com/books?id=', 'Malaysia', 'which ', 'that ', '|isbn=', 'December ', 'March ', 'language', 'June ', 'January ', 'September ', 'article', '199', 'April ', '196', 'was ', 'from ', 'November ', '|website=', 'national', 'May ', 'his', 'October ', 'July ', ' = ', 'August ', '<ref name="', '|location=', 'February ', 'world']
	l1 = ['{{cite news |', 'year', ' as ', 'are', '|first', '|last', '|url=http://', 'port', 'first', '|publisher=', '|url=https://', '|date=', '. ', '|url-status=', 'https://web.archive.org/web/', '|archive-url=', '|archive-date=', 'to ', '.com/', '200', 'http://', '|access-date=', '.org/', '|year=', '</ref>', '|title=', 'on ', '202', '\r\n', 'www.', 'in ', 'and ']
	l = ['{{', '}}', 'https://', 'of ', 'to', '<ref>', ', ', 'the ', '201', ']]', '[[', 'Singapore', 'url', 'the', 'an', 'on']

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

	i = 0
	while i < n:
		c = b[i]

		M = {
			8: 3,
			16: 4,
			32: 5,
			64: 6
		}

		# 000 - byte
		# 1aaaaa - letter (a-z), space, digit 0 - 4
		# 01aaaaa - letter (A - Z), -, digit 5 - 9
		# 0011 - l
		# 00100 - l1
		# 00101 - l2
		matches = L[c]
		matches = sorted(matches, key=lambda x:0 if x[0] == 'l2' else 1 if x[0] == 'l1' else 2)
		matches = [j for j in matches if b.startswith(j[1], i)]
		if len(matches) == 0:
			if ord('a') <= c <= ord('z') or c == ord(' ') or ord('0') <= c <= ord('4'):
				bits += [1]
				index = (c - ord('a')) if ord('a') <= c <= ord('z') else 26 if c == ord(' ') else 27 + (c - ord('0'))
				bits += to_bits(index, 5)
				i += 1
			elif ord('A') <= c <= ord('Z') or ord('5') <= c <= ord('9') or c == ord('-'):
				bits += [0, 1]
				index = (c - ord('A')) if ord('A') <= c <= ord('Z') else 26 if c == ord('-') else 27 + (c - ord('5'))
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
				bits += to_bits(l2.index(k), 5)
				i += len(k)
			elif t == 'l1':
				bits += [0, 0, 1, 0, 0]
				bits += to_bits(l1.index(k), 5)
				i += len(k)
			else:
				bits += [0, 0, 1, 1]
				bits += to_bits(l.index(k), 4)
				i += len(k)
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
