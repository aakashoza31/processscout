import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
FRAME_HEIGHT = 6.0
HEX_OUTER_RADIUS = 30.0
HEX_INNER_RADIUS = 20.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 2.0
COUNTERBORE_DIAMETER = 4.5
COUNTERBORE_DEPTH = 1.5
THROUGH_DEPTH = PLATE_THICKNESS + FRAME_HEIGHT
HOLE_CIRCLE_RADIUS = 32.0
HOLE_COUNT = 11

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
outer = s3d.extrude("frame outer", s3d.polygon(6, HEX_OUTER_RADIUS), FRAME_HEIGHT)
inner = s3d.extrude("frame inner tool", s3d.polygon(6, HEX_INNER_RADIUS), FRAME_HEIGHT)
frame = s3d.cut(outer, inner)
frame = s3d.at(frame, z=PLATE_THICKNESS)
result = s3d.join(plate, frame)
s3d.hole(result, HOLE_DIAMETER, depth=THROUGH_DEPTH, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))