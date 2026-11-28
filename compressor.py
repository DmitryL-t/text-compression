file = open('wiki_x.txt', 'rb')
b = file.read()
file.close()
import zlib, bz2, lzma
print('////', len(b))
print('zlib', len(zlib.compress(b, level=9)))
print(' bz2', len(bz2.compress(b, 9)))
print('lzma', len(lzma.compress(b, preset=9)))
def to_bits(i, N=8):
	return [int(i) for i in bin(i)[2:].zfill(N)]

def bytes_startswith(b1, b2, x):
	if x + len(b2) - 1 >= len(b1):
		return False
	for i in range(len(b2)):
		if b1[x + i] != b2[i]:
			return False
	return True

def find_starting_string(b1, lst, x):
	for i in lst:
		b = i if type(i) == bytes else bytes(i, 'utf-8')
		if bytes_startswith(b1, b, x):
			return i
	return None

def compress(b):
	bits = []
	i = 0
	n = len(b)
	flag = 0
	F = 0
	while i < n:
		c = b[i]

		M = {
			8: 3,
			16: 4,
			32: 5,
			64: 6
		}

		l2 = ['199', '195', ' = ', '[[Category:', ' as ', 'also ', '|newspaper=', 'books.google.com/books?id=', '===', 'Malaysia', 'which ', 'February', 'that ', 'his', 'language', 'national']
		l1 = ['196', '200', '202', 'from ', 'was ', 'October', '|website=', "{{", '<ref name="', '>\r', '|location=', 'January', '{{cite news |', 'year', 'are', '|first', '|last', '|publisher=', '|date=', '. ', '|url-status=', 'August', 'https://web.archive.org/web/', '|archive-url=', '|archive-date=', '|access-date=', 'http://', '<ref>', '</ref>', '|title=', '\r\n', 'www.']
		l = ['201', 'in ', 'and ', ' ', '}}', 'https://', 'of ', 'to', 'f>', ', ', 'the ', '[[', ']]', 'Singapore', 'url', 'on']
		k = find_starting_string(b, l2, i)
		if k:
			bits += [1, 1, 1]
			bits += to_bits(l2.index(k), 4)
			i += len(bytes(k, 'utf-8'))
		else:
			k = find_starting_string(b, l1, i)
			if k:
				bits += [1, 1, 0]
				bits += to_bits(l1.index(k), 5)
				i += len(bytes(k, 'utf-8'))
			else:
				k = find_starting_string(b, l, i)
				if k:
					bits += [1, 0]
					bits += to_bits(l.index(k), 4)
					i += len(bytes(k, 'utf-8'))
				else:
					bits += [0]
					bits += to_bits(c, 8)
					i += 1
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
