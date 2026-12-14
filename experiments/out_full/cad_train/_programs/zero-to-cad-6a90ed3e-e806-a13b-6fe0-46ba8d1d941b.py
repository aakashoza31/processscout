import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
BASE_HEIGHT = 10.0
DOME_RADIUS = 18.0
DOME_HEIGHT = 12.0
CENTRAL_BOLT_DIAMETER = 6.0
LIP_CHAMFER = 1.0
SEAT_DEPTH = 2.0
SEAT_MARGIN = 2.0

total_height = BASE_HEIGHT + DOME_HEIGHT
seat_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS - SEAT_MARGIN
cup = s3d.cylinder("Cup", OUTER_DIAMETER, total_height)
s3d.hole(cup, CENTRAL_BOLT_DIAMETER)
cavity = s3d.at(s3d.cylinder("Inner cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, total_height - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cup, cavity)
recess = s3d.at(s3d.sphere("Spherical recess", 2 * DOME_RADIUS), z=BASE_HEIGHT - DOME_HEIGHT)
s3d.cut(cup, recess)
s3d.cut(cup, s3d.cylinder("Bearing seat", 2 * seat_radius, SEAT_DEPTH))
s3d.chamfer(cup, LIP_CHAMFER, edges="top", angle=30)
