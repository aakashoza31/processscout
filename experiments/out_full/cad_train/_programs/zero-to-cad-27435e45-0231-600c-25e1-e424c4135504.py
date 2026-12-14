import sand3d as s3d

FLANGE_OUTER_DIA = 80.0
FLANGE_THICKNESS = 8.0
COLLAR_DIA = 50.0
COLLAR_HEIGHT = 12.0
HOLE_DIA = 8.5
HOLE_RADIUS = 30.0
CHAMFER_DISTANCE = 2.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_LENGTH = (FLANGE_OUTER_DIA - COLLAR_DIA) / 2 - 5.0
RIB_COUNT = 3
HOLE_COUNT = 3

base = s3d.cylinder("Flange", FLANGE_OUTER_DIA, FLANGE_THICKNESS)
collar = s3d.extrude("Collar", s3d.circle(COLLAR_DIA), COLLAR_HEIGHT, taper=CHAMFER_DISTANCE / COLLAR_HEIGHT * 45)
collar = s3d.at(collar, z=FLANGE_THICKNESS)
s3d.join(base, collar)
rib_center_radius = FLANGE_OUTER_DIA / 2 - RIB_LENGTH / 2
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_center_radius), z=0, rz=90)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIA, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS), depth=FLANGE_THICKNESS)
