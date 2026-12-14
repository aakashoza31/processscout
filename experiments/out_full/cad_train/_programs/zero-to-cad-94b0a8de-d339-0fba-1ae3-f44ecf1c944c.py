import sand3d as s3d

OUTER_RADIUS = 25.0
INNER_RADIUS = 15.0
LENGTH = 80.0
WALL_THICKNESS = 4.0
INLET_WIDTH = 10.0
INLET_DEPTH = 5.0
CHAMFER_SIZE = 1.0
OIL_GROOVE_WIDTH = 6.0
OIL_GROOVE_DEPTH = 3.0
VENT_HOLE_DIA = 2.0
VENT_ROWS = 4
VENT_COLS = 6
VENT_SPACING = 8.0

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.pocket(body, s3d.rect(INLET_WIDTH, INLET_DEPTH), depth=INLET_DEPTH, on=body.face("top").move(y=OUTER_RADIUS - INLET_WIDTH / 2))
s3d.chamfer(body, CHAMFER_SIZE, edges="pocket.side", angle=30)
