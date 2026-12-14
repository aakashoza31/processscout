import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
EDGE_CLEARANCE = 4.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_HOLE_OFFSET_X = 15.0
BOLT_HOLE_OFFSET_Y = 12.0
CHAMFER_SIZE = 0.5
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_OFFSET = 20.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
base = s3d.at(s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS), z=RIB_HEIGHT)
pad = s3d.at(s3d.extrude("platform", s3d.rect(PLATE_LENGTH - 2 * RIB_WIDTH, PLATE_WIDTH - 2 * RIB_WIDTH), RIB_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(base, pad)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS + 2 * RIB_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, BOLT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * (EDGE_CLEARANCE + BOLT_HOLE_OFFSET_X), PLATE_WIDTH - 2 * (EDGE_CLEARANCE + BOLT_HOLE_OFFSET_Y)))
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=30)
slots = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS / 2), z=RIB_HEIGHT)
s3d.cut(base, slots)
rib_x = s3d.at(s3d.extrude("long rib", s3d.rect(PLATE_LENGTH - 2 * EDGE_CLEARANCE, RIB_WIDTH), RIB_HEIGHT), z=0)
rib_y = s3d.at(s3d.extrude("cross rib", s3d.rect(RIB_WIDTH, PLATE_LENGTH - 2 * EDGE_CLEARANCE), RIB_HEIGHT), z=0)
s3d.join(base, rib_x, rib_y)