import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
HEX_FRAME_SIDE = 30.0
HEX_FRAME_THICKNESS = 4.0
HEX_FRAME_HEIGHT = 12.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 4.0
HOLE_PATTERN_RADIUS = 20.0
HOLE_COUNT = 8
OUTER_DIAMETER = 2 * HEX_FRAME_SIDE
INNER_DIAMETER = OUTER_DIAMETER - 2 * HEX_FRAME_THICKNESS

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
outer = s3d.extrude("frame outer", s3d.polygon(6, OUTER_DIAMETER), HEX_FRAME_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
inner = s3d.extrude("frame inner cutter", s3d.polygon(6, INNER_DIAMETER), HEX_FRAME_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
frame = s3d.cut(outer, inner)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))