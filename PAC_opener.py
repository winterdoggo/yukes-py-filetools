import sys, os

def get(path):
    with open(path, "rb") as f:
        num = int.from_bytes(f.read(4), "little")
        # .. 01 .. .. / .. .. .. .. / 10 .. .. .. always?
        for i in range(num):
            f.seek(0x10 + (i * 0x20), 0)
            name = str(f.read(16).decode()).replace("\0", "")
            ext = str(f.read(4).decode()).replace("\0", "")
            output = name+"."+ext
            size = int.from_bytes(f.read(4), "little")
            spot = int.from_bytes(f.read(4), "little")
            if int.from_bytes(f.read(4)) != 0:
                print("LOOK OUT!!!!")
                sys.exit()
            # read dir success; now get the stuff and make file
            print(name+"."+ext + " ("+str(size)+" bytes at offset "+str(spot)+")")
            with open(output, "wb") as newf:
                f.seek(spot, 0)
                newf.write(f.read(size))

try:
    path = sys.argv[1]
except:
    print("Please provide a path")
    sys.exit()

print(path)
get(path)
