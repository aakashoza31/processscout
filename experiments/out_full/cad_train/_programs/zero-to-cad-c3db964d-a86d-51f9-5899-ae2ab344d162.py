import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 40.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_AXIAL_HEIGHT = 20.0
RIB_BASE_Z = 10.0
TAP_DIAMETER = 10.0
TAP_DEPTH = 30.0
FILLET_RADIUS = 1.0

body = s3d.tube("body", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT)
rib = s3d.at(s3d.extrude("rib", s3d.circle(2 * (OUTER_DIAMETER / 2 - WALL_THICKNESS + RIB_HEIGHT)), RIB_AXIAL_HEIGHT), z=RIB_BASE_Z)
s3d.join(body, rib)
s3d.hole(body, TAP_DIAMETER, depth=TAP_DEPTH, on=body.face("top"))
s3d.soften(body, FILLET_RADIUS, angle=20)