import sys, os

def get(place):
    loc = os.path.dirname(place)
    with open(place, "rb") as f:
        allsize = int.from_bytes(f.read(4), "little") # byte length of all dir
        print("Dir bytes: " + str(allsize))
        allcount = int(allsize/40) # number of things
        print("Which means: " + str(allcount) + " entries.")
        datSize = int.from_bytes(f.read(4), "little") # byte length of data
        print("Size of the data: " + str(datSize) + " bytes")
        dirOffset = int.from_bytes(f.read(4), "little") # offset dirs
        datOffset = int.from_bytes(f.read(4), "little") # offset dat
        print("Directory at " + str(dirOffset) + " / Data at " + str(datOffset))

        # MISSING: 1?

        for i in range(allcount):
            starting = dirOffset + (0x28 * i)
            f.seek(starting, 0)
            if 0x00 in f.read(1):
                isdir = True
                f.seek(1,1)
                fNum = int.from_bytes(f.read(2), "little") # number inside
            else:
                isdir = False
                f.seek(1,1)
                fSize = int.from_bytes(f.read(2), "little") * 32 # size of file
            # MISSING 1?
            fName = str(f.read(8).decode()).replace("\0", "")
            # Missing LOTS????
            f.seek(24,1)
            if isdir:
                dirN = int.from_bytes(f.read(4), "little")
                loc = os.path.join(loc, fName)
                os.mkdir(loc)
            else:
                fOff = int.from_bytes(f.read(4), "little")
                f.seek(datOffset + fOff, 0)
                finish = os.path.join(loc, fName)
                with open(finish, "wb") as newf:
                    newf.write(f.read(fSize))
                # MAKE FILE HERE (datOffset + fOff)
            print("From " + str(starting) + ", dir " + str(isdir) + ": " + fName) # a

try:
    path = sys.argv[1]
except:
    print("Please include a file path")
    sys.exit()

get(path)
    
