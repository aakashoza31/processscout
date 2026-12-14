import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
CORNER_FILLET = 4.0
FRAME_OUTER_DIA = 70.0
FRAME_INNER_DIA = 60.0
FRAME_HEIGHT = 10.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_ANGLE = 45.0
SCREW_HOLE_DIAMETER = 2.5
EDGE_CHAMFER = 0.5
SCREW_CHAMFER = 0.3

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=CORNER_FILLET), BASE_THICKNESS)
ring_height = FRAME_HEIGHT / 2
cap_height = FRAME_HEIGHT - ring_height
ring = s3d.at(s3d.tube("Frame wall", FRAME_OUTER_DIA, FRAME_INNER_DIA, ring_height), z=BASE_THICKNESS)
cap = s3d.at(s3d.cylinder("Frame roof", FRAME_OUTER_DIA, cap_height), z=BASE_THICKNESS + ring_height)
s3d.join(base, ring, cap)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.grid(4, 1, 20.0).move(y=-30.0))
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.grid(3, 1, 20.0).move(y=-10.0))
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.grid(4, 1, 20.0).move(y=10.0))
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.grid(3, 1, 20.0).move(y=30.0))
s3d.chamfer(base, EDGE_CHAMFER, angle=45.0)