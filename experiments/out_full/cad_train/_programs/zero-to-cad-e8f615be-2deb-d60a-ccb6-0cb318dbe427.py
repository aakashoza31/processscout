import sand3d as s3d

BASE_OUTER_RADIUS = 30.0
TOP_OUTER_RADIUS = 35.0
BASE_THICKNESS = 8.0
TOP_THICKNESS = 6.0
LOFT_HEIGHT = 20.0
OFFSET_DISTANCE = 5.0
PLATE_MARGIN = 2.0
VENT_HOLE_DIAMETER = 2.0
VENT_HOLE_PITCH = 6.0
VENT_ROWS = 5
VENT_COLS = 5
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_OFFSET = 25.0
CHAMFER_DIST = 0.8

base_radius = BASE_OUTER_RADIUS + PLATE_MARGIN
top_radius = TOP_OUTER_RADIUS + PLATE_MARGIN
top_z = BASE_THICKNESS + LOFT_HEIGHT
height = top_z + TOP_THICKNESS
body = s3d.cylinder("Body", 2 * base_radius, BASE_THICKNESS)
upper = s3d.at(s3d.cylinder("Top", 2 * top_radius, TOP_THICKNESS), z=top_z)
s3d.join(body, upper)
loft = s3d.loft("Loft", s3d.at(s3d.circle(2 * BASE_OUTER_RADIUS), x=OFFSET_DISTANCE, z=BASE_THICKNESS), s3d.at(s3d.circle(2 * TOP_OUTER_RADIUS), x=-OFFSET_DISTANCE, z=top_z))
s3d.join(body, loft)
s3d.hole(body, VENT_HOLE_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_HOLE_PITCH, VENT_HOLE_PITCH).move(z=height))
s3d.hole(body, MOUNTING_HOLE_DIAMETER, on=s3d.ring(4, MOUNTING_HOLE_OFFSET).move(z=height))