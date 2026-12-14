import sand3d as s3d

OUTER_RADIUS = 30.0
BODY_LENGTH = 60.0
BORE_RADIUS = 12.0
RECESS_RADIUS = 10.0
FILLET_RADIUS = 2.0
FLANGE_RADIUS = 40.0
FLANGE_THICKNESS = 5.0
HOLE_CLEARANCE_DIAMETER = 11.0
HOLE_SPACING = 25.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 8.0

body = s3d.cylinder("body", 2 * OUTER_RADIUS, BODY_LENGTH)
s3d.hole(body, 2 * BORE_RADIUS)
recess = s3d.at(s3d.cylinder("recess cutter", 2 * RECESS_RADIUS, BODY_LENGTH + 2 * FLANGE_THICKNESS), x=OUTER_RADIUS - RECESS_RADIUS, y=BODY_LENGTH / 2 + FLANGE_THICKNESS, z=BODY_LENGTH / 2, rx=90)
boundary = s3d.box("recess boundary", 2 * OUTER_RADIUS, BODY_LENGTH + 2 * FLANGE_THICKNESS, BODY_LENGTH)
s3d.intersect(recess, boundary)
s3d.fillet(recess, FILLET_RADIUS)
s3d.cut(body, recess)
flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=(BODY_LENGTH - FLANGE_THICKNESS) / 2)
s3d.join(body, flange)
s3d.hole(body, HOLE_CLEARANCE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
rib = s3d.at(s3d.box("internal rib", RIB_HEIGHT, RIB_WIDTH, RIB_THICKNESS), x=BORE_RADIUS / 2, y=RIB_HEIGHT / 2, z=BODY_LENGTH / 2, rz=90)
s3d.join(body, rib)