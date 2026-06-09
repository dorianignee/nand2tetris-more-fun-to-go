def toBigEndianInt(bytes):
  num = list(bytes)
  num.reverse()
  return int.from_bytes(num)

def reverseBits(word):
  bits = list("{:016b}".format(word))
  bits.reverse()
  return int("".join(bits), 2)

with open("./Picture.bmp", mode="rb") as pic:
  # read bitmap header
  magic = "".join([chr(c) for c in pic.read(2)]) # "magic number" should be "BM"
  print("magic:", magic)
  if magic != "BM": raise("This is not a Bitmap file")

  file_size = toBigEndianInt(pic.read(4))
  print("file size:", file_size)
  reserved = toBigEndianInt(pic.read(4))
  print("reserved:", reserved)
  offset = toBigEndianInt(pic.read(4))
  print("offset:", offset)

  # skip rest of header
  already_read = 14
  pic.read(offset-already_read)

  # read raw bitmap lines
  bitmap = []
  bytes = pic.read(2)
  while len(bytes) > 0:
    line = []
    word = 0
    while word < 32:
      # reverse bits because Hack Screen draws the bits
      # from least significant to most significant (left to right)
      line.append(reverseBits(int.from_bytes(bytes)))
      bytes = pic.read(2)
      word += 1
    bitmap.append(line)

# reverse all lines (chunks of 32 words)
# bitmap is from bottom left to top right
# Hack Screen is from top left to bottom right
bitmap.reverse()

# flatten bitmap
bitmap = [word for row in bitmap for word in row]

# generate Hack Assembler File
ramAddr = 0x4000 # start of screen memory
with open("./ListPic.asm", mode="wt", encoding="utf-8") as asm:
  prev = 0
  for word in bitmap:
    if word == 0xffff:
      asm.write(f"@{ramAddr}\n")
      asm.write("M=0\n")
    elif word == 0:
      asm.write(f"@{ramAddr}\n")
      asm.write("M=-1\n")
    elif word == 0xfffe:
      asm.write(f"@{ramAddr}\n")
      asm.write("M=1\n")
    elif word == prev:
      asm.write(f"@{ramAddr}\n")
      asm.write("M=D\n")
    elif word == (~prev&0xffff):
      asm.write(f"@{ramAddr}\n")
      asm.write("M=!D\n")
    elif word >= 2**15:
      asm.write(f"@{~word & 0xffff}\n")
      asm.write("D=A\n")
      asm.write(f"@{ramAddr}\n")
      asm.write("M=D\n")
      prev = word
    else:
      asm.write(f"@{word}\n")
      asm.write("D=!A\n")
      asm.write(f"@{ramAddr}\n")
      asm.write("M=D\n")
      prev = word
    ramAddr += 1

                             

