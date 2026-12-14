import sand3d as s3d

OUTER_RADIUS = 40
WALL_THICKNESS = 4
BASE_THICKNESS = 6
HEIGHT = 30
RIB_WIDTH = 10
RIB_THICKNESS = 3
RIB_HEIGHT = 12
RIB_ROWS = 3
RIB_COLS = 3
RIB_CLEARANCE = 2
VALVE_HOLE_DIAMETER = 12
VALVE_HOLE_DEPTH = 20
CHAMFER_SIZE = 1.5

inner_radius = OUTER_RADIUS - WALL_THICKNESS
max_offset = inner_radius - RIB_CLEARANCE - RIB_WIDTH / 2
spacing = 2 * max_offset / (RIB_COLS - 1)

body = s3d.extrude("Body", s3d.circle(2 * OUTER_RADIUS), HEIGHT)
s3d.pocket(body, s3d.circle(2 * inner_radius), depth=HEIGHT - BASE_THICKNESS, on=body.face("top"))
s3d.chamfer(body, CHAMFER_SIZE, edges="top")

def rib():
    return s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)

ribs = s3d.at(rib(), on=s3d.grid(RIB_COLS, RIB_ROWS, spacing, spacing), z=BASE_THICKNESS)
s3d.join(body, ribs)
s3d.hole(body, VALVE_HOLE_DIAMETER, depth=VALVE_HOLE_DEPTH, on=body.face("top"))