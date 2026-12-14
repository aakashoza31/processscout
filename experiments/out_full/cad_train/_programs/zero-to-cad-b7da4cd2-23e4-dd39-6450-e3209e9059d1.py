import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 8.0
BASE_CHAMFER = 1.0
FRAME_OUTER_DIAMETER = 70.0
FRAME_INNER_DIAMETER = 60.0
FRAME_HEIGHT = 6.0
FRAME_CHAMFER = 0.5
HOLE_RADIUS = 2.0
HOLE_COUNT = 14
HOLE_CIRCLE_RADIUS = 30.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=BASE_CHAMFER), BASE_THICKNESS)
outer = s3d.extrude("frame outer", s3d.polygon(8, FRAME_OUTER_DIAMETER), FRAME_HEIGHT)
inner = s3d.extrude("frame opening", s3d.polygon(8, FRAME_INNER_DIAMETER), FRAME_HEIGHT + BASE_THICKNESS + FRAME_HEIGHT)
frame = s3d.cut(outer, inner)
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
s3d.hole(base, HOLE_RADIUS * 2, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS), depth=BASE_THICKNESS)
