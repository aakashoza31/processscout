import sand3d as s3d

OUTER_DIAMETER = 60.0
CAP_HEIGHT = 15.0
WALL_THICKNESS = 3.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 8.0
TUBE_DIAMETER = 12.0
CHAMFER_DIST = 0.5
RIB_WIDTH = 3.0
RIB_DEPTH = 2.0
RIB_HEIGHT = 5.0
RIB_SPACING = 12.0
RIB_COLS = 4
RIB_ROWS = 3

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity tool", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
s3d.hole(cap, TUBE_DIAMETER)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(RIB_COLS, RIB_ROWS, RIB_SPACING, RIB_SPACING))
s3d.join(cap, ribs)
s3d.chamfer(cap, CHAMFER_DIST, edges="top", angle=30)
