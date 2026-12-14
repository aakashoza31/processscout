import sand3d as s3d

ROD_RADIUS = 12.7
ROD_LENGTH = 1066.8
HOLE_RADIUS = 7.9375
HOLE_DEPTH = 25.4
HOLE_COUNT = 4
HOLE_OFFSET = 127.0
HOLE_SPACING = 279.4

rod = s3d.at(s3d.cylinder("Rod", 2 * ROD_RADIUS, ROD_LENGTH), rx=90, y=ROD_LENGTH / 2, z=ROD_RADIUS)
hole_frames = s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING, on=s3d.Frame((0, ROD_LENGTH / 2 - HOLE_OFFSET, ROD_RADIUS), normal=(1, 0, 0), up=(0, 1, 0)))
s3d.hole(rod, 2 * HOLE_RADIUS, on=hole_frames, depth=HOLE_DEPTH)