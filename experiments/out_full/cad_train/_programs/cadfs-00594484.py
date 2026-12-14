import sand3d as s3d
LENGTH = 152.4
HEIGHT = 50.8
STEP = 25.4
NOTCH_START = 101.6
NOTCH_END = 127.0
DEPTH = 152.4
OFFSET = 25.4

profile = s3d.poly([(0, 0), (LENGTH, 0), (LENGTH, HEIGHT), (NOTCH_END, HEIGHT), (NOTCH_END, STEP), (NOTCH_START, STEP), (NOTCH_START, HEIGHT), (0, HEIGHT)])
part = s3d.extrude("Part", profile, DEPTH)
s3d.at(part, x=-LENGTH / 2, y=-HEIGHT / 2, z=0)