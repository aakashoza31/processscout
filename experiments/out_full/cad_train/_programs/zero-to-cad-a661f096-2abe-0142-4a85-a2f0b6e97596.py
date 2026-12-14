import sand3d as s3d

TOTAL_LENGTH = 80.0
CAP_DIAMETER = 25.0
CAP_THICKNESS = 8.0
WEB_HEIGHT = 30.0
WEB_THICKNESS = 6.0
Z_LEG_THICKNESS = 4.0
Z_LEG_OFFSET = 8.0
BEARING_HOLE_DIAMETER = 10.0
PISTON_HOLE_DIAMETER = 8.0
CHAMFER_DIST = 0.5
FILLET_RADIUS = 1.0

CENTRAL_LENGTH = TOTAL_LENGTH - 2 * CAP_THICKNESS
lower_cap = s3d.extrude("lower cap", s3d.circle(CAP_DIAMETER), CAP_THICKNESS)
upper_cap = s3d.at(s3d.extrude("upper cap", s3d.circle(CAP_DIAMETER), CAP_THICKNESS), z=TOTAL_LENGTH - CAP_THICKNESS)
s3d.chamfer(upper_cap, CHAMFER_DIST, edges="top", angle=45)
web = s3d.at(s3d.box("central web", WEB_THICKNESS, WEB_HEIGHT, CENTRAL_LENGTH), z=CAP_THICKNESS)
lower_leg = s3d.at(s3d.box("lower Z leg", Z_LEG_THICKNESS, WEB_HEIGHT, Z_LEG_OFFSET), x=-WEB_THICKNESS / 2 + Z_LEG_THICKNESS / 2, z=CAP_THICKNESS)
upper_leg = s3d.at(s3d.box("upper Z leg", Z_LEG_THICKNESS, WEB_HEIGHT, CENTRAL_LENGTH - Z_LEG_OFFSET), x=WEB_THICKNESS / 2 - Z_LEG_THICKNESS / 2, z=CAP_THICKNESS + Z_LEG_OFFSET)
result = s3d.join(lower_cap, upper_cap, web, lower_leg, upper_leg)
s3d.hole(result, BEARING_HOLE_DIAMETER)
s3d.fillet(result, FILLET_RADIUS, edges="top")