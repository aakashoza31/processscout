import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
FRAME_OUTER_RADIUS = 35.0
FRAME_INNER_RADIUS = 25.0
FRAME_HEIGHT = 8.0
EDGE_FILLET = 1.5
BOTTOM_CHAMFER = 0.5
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_ANGLE = 90.0
HOLE_RADIUS = 30.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET), BASE_THICKNESS)
s3d.chamfer(base, BOTTOM_CHAMFER, edges="bottom")
outer = s3d.polygon(6, FRAME_OUTER_RADIUS)
inner = s3d.polygon(6, FRAME_INNER_RADIUS)
frame_profile = s3d.offset(outer, 0)
frame = s3d.extrude("Frame", outer, FRAME_HEIGHT)
s3d.hole(frame, FRAME_INNER_RADIUS, depth=FRAME_HEIGHT)
s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, HOLE_RADIUS), depth=BASE_THICKNESS+FRAME_HEIGHT)