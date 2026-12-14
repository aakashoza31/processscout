import sand3d as s3d

SIDE = 2 * 50.8
BASE_OFFSET = 25.4
THICKNESS = 19.05
GROOVE_PITCH = 12.7
GROOVE_COUNT = 7
GROOVE_WIDTH = 2 * 0.397
GROOVE_DEPTH = 1 / 406.4

slab = s3d.box("slab", SIDE, SIDE, THICKNESS)
groove = s3d.box("groove", GROOVE_WIDTH, SIDE + 1, GROOVE_DEPTH)
grooves = s3d.at(groove, on=s3d.grid(GROOVE_COUNT, 1, GROOVE_PITCH), z=THICKNESS - GROOVE_DEPTH)
s3d.cut(slab, grooves)