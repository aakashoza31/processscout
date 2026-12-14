import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_THICKNESS = 5.0
FLANGE_HEIGHT = 2.0
VENT_DIAMETER = 40.0
VENT_HOLE_DIA = 5.0
VENT_HOLE_COUNT = 12
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_PITCH = 60.0
FILLET_RADIUS = 0.5
RIB_HEIGHT = 1.0
RIB_WIDTH = 5.0

plate = s3d.at(s3d.cylinder("Plate", OUTER_DIAMETER, BASE_THICKNESS), z=RIB_HEIGHT)
s3d.fillet(plate, FILLET_RADIUS)
s3d.hole(plate, VENT_HOLE_DIA, on=s3d.ring(VENT_HOLE_COUNT, VENT_DIAMETER / 2 - VENT_HOLE_DIA))
s3d.hole(plate, MOUNTING_HOLE_DIA, on=s3d.ring(4, MOUNTING_HOLE_PITCH / 2))
rib_length = OUTER_DIAMETER / 2 - FLANGE_HEIGHT
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), z=0)
cross_rib = s3d.at(s3d.box("Cross rib", RIB_WIDTH, rib_length, RIB_HEIGHT), z=0, rz=90)
s3d.join(plate, rib, cross_rib)