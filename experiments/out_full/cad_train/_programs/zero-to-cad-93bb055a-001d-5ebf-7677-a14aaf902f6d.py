import sand3d as s3d

FLANGE_OUTER_DIA = 60.0
FLANGE_THICKNESS = 10.0
WEB_DIAMETER = 12.0
WEB_LENGTH = 30.0
CLEARANCE_HOLE_DIA = 6.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_SPACING = 15.0

flange = s3d.extrude("flange", s3d.circle(FLANGE_OUTER_DIA), FLANGE_THICKNESS)
web = s3d.at(s3d.cylinder("web", WEB_DIAMETER, WEB_LENGTH), z=FLANGE_THICKNESS)
s3d.join(flange, web)
s3d.hole(flange, CLEARANCE_HOLE_DIA, depth=FLANGE_THICKNESS + WEB_LENGTH)
s3d.hole(flange, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS, start=0, angle=360), depth=FLANGE_THICKNESS)
s3d.fillet(flange, FILLET_RADIUS)
RIB_COUNT = int((FLANGE_OUTER_DIA - 2 * CLEARANCE_HOLE_DIA) // RIB_SPACING)
RIB_LENGTH = (FLANGE_OUTER_DIA - CLEARANCE_HOLE_DIA) / 2 - 5
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_LENGTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0, start=0, angle=360), z=-RIB_HEIGHT)
s3d.join(flange, ribs)