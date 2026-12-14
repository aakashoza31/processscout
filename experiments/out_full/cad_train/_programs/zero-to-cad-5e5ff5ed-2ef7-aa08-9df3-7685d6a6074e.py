import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 25.0
FRAME_HEIGHT = 10.0
INNER_FILLET_RADIUS = 1.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 7

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=INNER_FILLET_RADIUS), BASE_THICKNESS)
outer = s3d.at(s3d.cylinder("frame outer", FRAME_OUTER_RADIUS * 2, FRAME_HEIGHT), z=BASE_THICKNESS)
inner = s3d.at(s3d.cylinder("frame inner", FRAME_INNER_RADIUS * 2, FRAME_HEIGHT), z=BASE_THICKNESS)
frame = s3d.cut(outer, inner)
s3d.join(base, frame)
hole_radius = (FRAME_INNER_RADIUS + FRAME_OUTER_RADIUS) / 2
hole_frames = s3d.ring(HOLE_COUNT, hole_radius, angle=360.0 / (HOLE_COUNT - 1))
s3d.hole(base, HOLE_DIAMETER, depth=BASE_THICKNESS + FRAME_HEIGHT, on=hole_frames)
