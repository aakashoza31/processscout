import sand3d as s3d
BASE_HALF_LENGTH = 33.5
BASE_HALF_WIDTH = 8.0
BASE_CORNER_RADIUS = 3.0
BASE_THICKNESS = 3.0
HOLE_X = 26.5
HOLE_RADIUS = 3.5
PAD_HALF_LENGTH = 6.0
PAD_HALF_WIDTH = 5.0
PAD_CORNER_RADIUS = 2.0
PAD_HEIGHT = 3.5
part = s3d.extrude("part", s3d.rect(2 * BASE_HALF_LENGTH, 2 * BASE_HALF_WIDTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
pads = s3d.extrude("pads", s3d.rect(2 * PAD_HALF_LENGTH, 2 * PAD_HALF_WIDTH, r=PAD_CORNER_RADIUS), PAD_HEIGHT)
pads = s3d.at(pads, on=s3d.grid(2, 1, 2 * HOLE_X), z=BASE_THICKNESS)
s3d.join(part, pads)
s3d.hole(part, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_X))