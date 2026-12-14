import sand3d as s3d

OUTER_RADIUS = 40.0
WALL_THICKNESS = 5.0
HEIGHT = 30.0
FLANGE_THICKNESS = 5.0
FLANGE_WIDTH = 15.0
RIB_LENGTH = 10.0
RIB_THICKNESS = 3.0
RIB_OUTWARD = 4.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 0.5

body = s3d.extrude("Bracket", s3d.circle(2 * (OUTER_RADIUS + FLANGE_WIDTH)), HEIGHT)
recess = s3d.at(s3d.cylinder("recess", 2 * OUTER_RADIUS, FLANGE_THICKNESS), z=HEIGHT-FLANGE_THICKNESS)
body = s3d.cut(body, recess)
bore = s3d.cylinder("bore", 2 * WALL_THICKNESS, HEIGHT)
body = s3d.cut(body, bore)
center_radius = OUTER_RADIUS + FLANGE_WIDTH / 2
side_bore = s3d.at(s3d.cylinder("side bore", HOLE_DIAMETER, 2 * (OUTER_RADIUS + FLANGE_WIDTH + COUNTERSINK_DIAMETER)), x=center_radius, y=0, z=0, rx=90)
body = s3d.cut(body, side_bore)