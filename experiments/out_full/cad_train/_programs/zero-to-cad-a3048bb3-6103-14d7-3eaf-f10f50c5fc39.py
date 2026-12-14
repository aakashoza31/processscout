import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
HEX_RADIUS = 22.0
FRAME_THICKNESS = 3.0
FRAME_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_BASE = 0.6
CHAMFER_FRAME = 0.4

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_BASE), BASE_THICKNESS)
outer = s3d.polygon(6, HEX_RADIUS)
inner = s3d.polygon(6, HEX_RADIUS - FRAME_THICKNESS)
frame_profile = s3d.offset(outer, -CHAMFER_FRAME)
frame = s3d.extrude("frame", frame_profile, FRAME_HEIGHT)
frame_inner = s3d.extrude("frame_inner", inner, FRAME_HEIGHT)
s3d.at(frame, z=BASE_THICKNESS)
s3d.at(frame_inner, z=BASE_THICKNESS)
s3d.cut(frame, frame_inner)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))