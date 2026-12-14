import sand3d as s3d

WIDTH = 48
THICKNESS = 34.5
LENGTH = 84
HOLE_SPACING_X = 17.5
HOLE_SPACING_Z = 35
HOLE_OFFSET_Z = 24.5
HOLE_RADIUS = 3
HOLE_DEPTH = 10
HOLE_SEGMENTS = 48

block = s3d.box("Block", WIDTH, THICKNESS, LENGTH)
hole_frame = s3d.Frame((0, THICKNESS / 2, HOLE_OFFSET_Z + HOLE_SPACING_Z / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(block, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.grid(2, 2, 2 * HOLE_SPACING_X, HOLE_SPACING_Z, on=hole_frame))