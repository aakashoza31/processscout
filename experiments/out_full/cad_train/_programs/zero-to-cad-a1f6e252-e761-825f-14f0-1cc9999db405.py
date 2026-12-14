import sand3d as s3d

TROUGH_LEN = 80.0
TROUGH_WIDTH = 40.0
TROUGH_DEPTH = 30.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 1.5
RIB_THICKNESS = 3.0
RIB_HEIGHT = 10.0
DRAIN_DIAMETER = 4.0

cavity = s3d.at(s3d.extrude("cavity", s3d.rect(TROUGH_LEN - 2 * WALL_THICKNESS, TROUGH_WIDTH - 2 * WALL_THICKNESS), TROUGH_DEPTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
trough = s3d.box("Trough", TROUGH_LEN, TROUGH_WIDTH, TROUGH_DEPTH)
s3d.cut(trough, cavity)
top_cut = s3d.at(s3d.extrude("top cut", s3d.rect(TROUGH_LEN - 2 * WALL_THICKNESS, TROUGH_WIDTH), WALL_THICKNESS + 0.01), z=TROUGH_DEPTH - WALL_THICKNESS / 2)
s3d.cut(trough, top_cut)
rib = s3d.at(s3d.box("Internal rib", TROUGH_LEN - 2 * WALL_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), y=TROUGH_WIDTH / 2 - WALL_THICKNESS - RIB_THICKNESS / 2, z=RIB_HEIGHT)
s3d.join(trough, rib)
s3d.hole(trough, DRAIN_DIAMETER, depth=WALL_THICKNESS, on=trough.face("bottom").move(y=TROUGH_WIDTH / 2 - WALL_THICKNESS - 5.0))
s3d.fillet(trough, FILLET_RADIUS, edges="bottom")