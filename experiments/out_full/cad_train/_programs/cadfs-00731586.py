import sand3d as s3d

SIDE = 110.0
SMALL_HOLE_DIAMETER = 2.5
CENTER_HOLE_DIAMETER = 8.0
HOLE_OFFSET = 15.5

block = s3d.box("Block", SIDE, SIDE, SIDE)
s3d.hole(block, CENTER_HOLE_DIAMETER, on=s3d.Frame((0, 0, SIDE / 2), (0, 0, 1)), depth=SIDE)
s3d.hole(block, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET).move(z=SIDE / 2), depth=SIDE)
s3d.hole(block, CENTER_HOLE_DIAMETER, on=s3d.Frame((0, 0, SIDE / 2), (0, 1, 0)), depth=SIDE)
s3d.hole(block, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET).move(z=SIDE / 2).turn(rx=90), depth=SIDE)
s3d.hole(block, CENTER_HOLE_DIAMETER, on=s3d.Frame((0, 0, SIDE / 2), (1, 0, 0)), depth=SIDE)
s3d.hole(block, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET).move(z=SIDE / 2).turn(ry=90), depth=SIDE)