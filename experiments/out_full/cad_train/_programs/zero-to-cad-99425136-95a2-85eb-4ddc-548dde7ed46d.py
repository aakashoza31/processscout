import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
FILLET_RADIUS = 6.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0
RIB_SPACING = 12.0
RIB_COUNT = 3
PILOT_HOLE_DIAMETER = 4.0
PILOT_HOLE_OFFSET_X = 20.0
PILOT_HOLE_OFFSET_Y = 0.0
CHAMFER_DIST = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
rib_profile = s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER_DIST)
rib = s3d.at(s3d.extrude("Rib", rib_profile, RIB_HEIGHT), x=-RIB_SPACING, z=PLATE_THICKNESS)
rib_middle = s3d.at(s3d.copy(rib), x=0)
rib_right = s3d.at(s3d.copy(rib), x=RIB_SPACING)
s3d.join(plate, rib, rib_middle, rib_right)
s3d.hole(plate, PILOT_HOLE_DIAMETER, on=(PILOT_HOLE_OFFSET_X, PILOT_HOLE_OFFSET_Y))