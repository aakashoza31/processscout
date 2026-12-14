import sand3d as s3d

BLOCK_WIDTH = 114.3
BLOCK_DEPTH = 152.4
BLOCK_HEIGHT = 63.5
GROOVE_LENGTH = 101.6
GROOVE_WIDTH = 3.175
GROOVE_DEPTH = 3.175
GROOVE_PITCH = 12.7
GROOVE_COUNT = 7
BORE_RADIUS = 3.175
BORE_DEPTH = 101.6
SHALLOW_BORE_DEPTH = 0.794
BORE_Z_OFFSET = 5.56
SHALLOW_BORE_X = -16.67

part = s3d.box("Part", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
grooves = s3d.grid(GROOVE_COUNT, 1, GROOVE_PITCH).turn(rz=90).move(z=BLOCK_HEIGHT)
s3d.pocket(part, s3d.slot(GROOVE_LENGTH, GROOVE_WIDTH), depth=GROOVE_DEPTH, on=grooves)
front = (0, -BLOCK_DEPTH / 2, 0)
bore_frames = [
    s3d.Frame((front[0], front[1], BLOCK_HEIGHT / 2 - 2 * BORE_Z_OFFSET), normal=(0, 1, 0), up=(0, 0, 1)),
    s3d.Frame((front[0], front[1], BLOCK_HEIGHT / 2 - BORE_Z_OFFSET), normal=(0, 1, 0), up=(0, 0, 1)),
    s3d.Frame((front[0], front[1], BLOCK_HEIGHT / 2 + BORE_Z_OFFSET), normal=(0, 1, 0), up=(0, 0, 1)),
    s3d.Frame((front[0], front[1], BLOCK_HEIGHT / 2 + 2 * BORE_Z_OFFSET), normal=(0, 1, 0), up=(0, 0, 1)),
]
s3d.hole(part, 2 * BORE_RADIUS, depth=BORE_DEPTH, on=bore_frames)
s3d.hole(part, 2 * BORE_RADIUS, depth=SHALLOW_BORE_DEPTH, on=s3d.Frame((SHALLOW_BORE_X, -BLOCK_DEPTH / 2, BLOCK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))