import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
BOSS_DIAMETER = 30.0
BOSS_DEPTH = 4.0
CLEARANCE_HOLE_DIAMETER = 5.5
HOLE_OFFSET = 15.0
EDGE_FILLET = 1.0
TOP_CHAMFER = 0.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(base, EDGE_FILLET, edges="side")
s3d.pocket(base, s3d.circle(BOSS_DIAMETER), depth=BOSS_DEPTH, on=base.face("top"))
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, PLATE_WIDTH - 2 * HOLE_OFFSET))
rib_length = PLATE_LENGTH - 2 * RIB_WIDTH
rib = s3d.at(s3d.box("rib", rib_length, RIB_WIDTH, RIB_HEIGHT), y=0, z=-RIB_HEIGHT / 2)
rib_pair = s3d.at(s3d.box("rib_pair", rib_length, RIB_WIDTH, RIB_HEIGHT), y=RIB_SPACING, z=-RIB_HEIGHT / 2)
s3d.join(base, rib, rib_pair)
s3d.chamfer(base, TOP_CHAMFER, edges="top", angle=45)