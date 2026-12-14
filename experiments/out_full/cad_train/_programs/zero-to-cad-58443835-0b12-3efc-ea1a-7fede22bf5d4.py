import sand3d as s3d

OUTER_DIAMETER = 100.0
HUB_DIAMETER = 30.0
DISC_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 10.0
WALL_THICKNESS = 3.0
HOLE_DIAMETER = 6.0
HOLE_ROWS = 3
HOLE_COLS = 6
HOLE_PITCH = 15.0
CHAMFER_DISTANCE = 1.0

base = s3d.cylinder("disc", OUTER_DIAMETER, DISC_THICKNESS)
hub = s3d.cylinder("hub", HUB_DIAMETER, DISC_THICKNESS + RIB_HEIGHT)
rim_outer = s3d.cylinder("rim outer", OUTER_DIAMETER, RIB_HEIGHT)
rim_inner = s3d.cylinder("rim inner", OUTER_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT)
rim = s3d.cut(rim_outer, rim_inner)
s3d.at(rim, z=DISC_THICKNESS)
s3d.join(base, hub, rim)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH, HOLE_PITCH))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")