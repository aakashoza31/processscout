import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
CLAMP_WIDTH = 30.0
CLAMP_DEPTH = 12.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8

rib_bottom_z = RIB_THICKNESS / 2 + RIB_HEIGHT / 2 - BASE_WIDTH / 2
split_height = BASE_THICKNESS / 2
split_rib_height = split_height - rib_bottom_z
rib = s3d.extrude("FuelBracket", s3d.rect(RIB_HEIGHT, RIB_THICKNESS, r=FILLET_RADIUS), split_rib_height)
s3d.at(rib, z=rib_bottom_z)