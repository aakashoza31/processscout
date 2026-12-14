import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 50.0
BASE_THICKNESS = 6.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 12.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 8.0
RIB_FILLET_RADIUS = 1.0
CLEARANCE_HOLE_DIAMETER = 4.5
HOLE_SPACING = 10.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, r=RIB_FILLET_RADIUS), RIB_HEIGHT)
rib = s3d.at(rib, z=BASE_THICKNESS)
s3d.join(base, rib)
s3d.pocket(base, s3d.rect(RIB_WIDTH * 0.6, RIB_LENGTH * 0.2), depth=RIB_HEIGHT / 2, on=base.face("top"))
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(1, 4, 0, HOLE_SPACING))