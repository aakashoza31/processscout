import sand3d as s3d

SIDE = 20.0
HOLE_RADIUS = 2.6
HOLE_DEPTH = 1.0
PAD_DEPTH = 1.0

block = s3d.at(s3d.box("Block", SIDE, SIDE, SIDE), z=1.0)
front = [s3d.Frame((0, 0, SIDE + 1)), s3d.Frame((-SIDE / 4, SIDE / 4, SIDE + 1)), s3d.Frame((-SIDE / 4, -SIDE / 4, SIDE + 1)), s3d.Frame((SIDE / 4, SIDE / 4, SIDE + 1)), s3d.Frame((SIDE / 4, -SIDE / 4, SIDE + 1))]
s3d.hole(block, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=front)
back = [s3d.Frame((-SIDE / 4, SIDE / 4, 0)), s3d.Frame((SIDE / 4, -SIDE / 4, 0))]
pads = s3d.at(s3d.cylinder("BackPad", 2 * HOLE_RADIUS, PAD_DEPTH), on=back)
s3d.join(block, pads)