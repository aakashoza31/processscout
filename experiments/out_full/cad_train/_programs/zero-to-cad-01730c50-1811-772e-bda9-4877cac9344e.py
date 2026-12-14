import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_LENGTH = 100.0
BRACKET_THICKNESS = 8.0
RIB_HEIGHT = 30.0
RIB_EXTRUDE = 6.0
BLIND_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = 5.0
FILLET_RADIUS = 2.0

plate = s3d.extrude("base_plate", s3d.rect(BRACKET_WIDTH, BRACKET_THICKNESS, r=FILLET_RADIUS), BRACKET_LENGTH)
rib_profile = s3d.poly([(0, 0), (RIB_EXTRUDE, BRACKET_LENGTH / 2), (0, BRACKET_LENGTH)])
rib = s3d.extrude("rib", rib_profile, RIB_EXTRUDE)
rib = s3d.at(rib, y=BRACKET_THICKNESS / 2 + RIB_EXTRUDE / 2 + 3, z=0, rx=90)
s3d.join(plate, rib)
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, BRACKET_LENGTH)))