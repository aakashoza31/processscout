import sand3d as s3d

OUTER_DIAMETER = 90
BASE_THICKNESS = 8
PAD_DIAMETER = 30
PAD_HEIGHT = 6
HOLE_DIAMETER = 5
HOLE_SPACING = 12
HOLE_COUNT = 5
HOLE_LINE_OFFSET = 30
CHAMFER_DISTANCE = 0.2

base = s3d.extrude("base", s3d.circle(OUTER_DIAMETER), BASE_THICKNESS)
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, pad)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=HOLE_LINE_OFFSET))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="cut")