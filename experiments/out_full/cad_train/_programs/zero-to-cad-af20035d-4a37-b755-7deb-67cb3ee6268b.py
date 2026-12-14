import sand3d as s3d

BODY_RADIUS = 20
BODY_LENGTH = 60
FLANGE_WIDTH = 60
FLANGE_DEPTH = 40
FLANGE_THICKNESS = 8
FLANGE_CUTOUT_DIAMETER = 20
POCKET_WIDTH = 30
POCKET_HEIGHT = 20
POCKET_DEPTH = 6
HOLE_DIAMETER = 3.2
HOLE_ROWS = 2
HOLE_COLS = 4
FLANGE_EDGE_CLEARANCE = 5
CHAMFER_SIZE = 1
BOSS_RADIUS = 8
BOSS_HEIGHT = 5
RIB_WIDTH = 2
RIB_HEIGHT = 4
RIB_SPACING = 10

body = s3d.cylinder("body", 2 * BODY_RADIUS, BODY_LENGTH)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=body.face("top"))
flange = s3d.at(s3d.box("flange", FLANGE_WIDTH, FLANGE_DEPTH, FLANGE_THICKNESS), z=BODY_LENGTH)
s3d.chamfer(flange, CHAMFER_SIZE, angle=45)
s3d.join(body, flange)
s3d.hole(body, FLANGE_CUTOUT_DIAMETER, on=(0, 0), depth=FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BODY_LENGTH + FLANGE_THICKNESS)
s3d.join(body, boss)
rib_count = int((FLANGE_WIDTH - 2 * FLANGE_EDGE_CLEARANCE) / RIB_SPACING) + 1
rib_pitch = (FLANGE_WIDTH - 2 * FLANGE_EDGE_CLEARANCE) / (rib_count - 1)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, FLANGE_DEPTH - 2 * FLANGE_EDGE_CLEARANCE, RIB_HEIGHT), on=s3d.grid(rib_count, 1, rib_pitch), z=BODY_LENGTH + FLANGE_THICKNESS)
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIAMETER, on=(0, 0), depth=FLANGE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT + 2)
hole_pitch_x = (FLANGE_WIDTH - 2 * FLANGE_EDGE_CLEARANCE) / (HOLE_COLS - 1)
hole_pitch_y = (FLANGE_DEPTH - 2 * FLANGE_EDGE_CLEARANCE) / (HOLE_ROWS - 1)
s3d.hole(body, HOLE_DIAMETER, depth=FLANGE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT + 2, on=s3d.grid(HOLE_COLS, HOLE_ROWS, hole_pitch_x, hole_pitch_y))