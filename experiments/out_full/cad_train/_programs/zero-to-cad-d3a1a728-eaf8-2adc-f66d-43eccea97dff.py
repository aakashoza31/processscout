import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 6.0
BASE_FILLET_VERT = 1.5
BASE_FILLET_BOTTOM = 1.0
RIM_HEIGHT = 8.0
RIM_CHAMFER = 0.5
HEX_RADIUS = 14.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 4.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 3.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 3.0
RIB_OFFSET = 10.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET_VERT), BASE_THICKNESS)
s3d.fillet(base, BASE_FILLET_BOTTOM, edges="bottom")
rim = s3d.at(s3d.extrude("Hexagonal rim", s3d.polygon(6, HEX_RADIUS), RIM_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(rim, RIM_CHAMFER, edges="top")
s3d.join(base, rim)
s3d.hole(base, HOLE_DIAMETER, on=(0, 0), depth=HOLE_DEPTH)