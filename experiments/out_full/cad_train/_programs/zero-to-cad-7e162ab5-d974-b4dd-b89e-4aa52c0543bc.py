import sand3d as s3d

BODY_DIAMETER = 60.0
BODY_LENGTH = 80.0
WALL_THICKNESS = 5.0
BORE_DIAMETER = 30.0
VENT_WIDTH = 20.0
VENT_HEIGHT = 15.0
VENT_DEPTH = WALL_THICKNESS + 2.0
VENT_HOLE_DIAMETER = 4.0
VENT_HOLE_ROWS = 2
VENT_HOLE_COLS = 5
VENT_HOLE_SPACING = 8.0
HOLE_EDGE_CLEARANCE = 2.0
LIP_THICKNESS = 3.0
LIP_HEIGHT = 6.0
LIP_CHAMFER = 2.0
BOSS_RADIUS = BORE_DIAMETER / 4.0
BOSS_HEIGHT = 8.0
BOSS_HOLE_DIAMETER = 6.0

body = s3d.tube("body", BODY_DIAMETER, BORE_DIAMETER, BODY_LENGTH)
vent_cutter = s3d.box("vent cutter", VENT_DEPTH + WALL_THICKNESS, VENT_WIDTH, VENT_HEIGHT)
vent_cutter = s3d.at(vent_cutter, x=BODY_DIAMETER / 2.0 - VENT_DEPTH / 2.0, y=0, z=BODY_LENGTH / 2.0 - VENT_HEIGHT / 2.0)
s3d.cut(body, vent_cutter)
vent_plane = s3d.Frame((BODY_DIAMETER / 2.0, 0, BODY_LENGTH / 2.0), normal=(1, 0, 0), up=(0, 0, 1))
vent_frames = s3d.grid(VENT_HOLE_COLS, VENT_HOLE_ROWS, VENT_HOLE_SPACING, VENT_HOLE_SPACING, on=vent_plane)
s3d.hole(body, VENT_HOLE_DIAMETER, on=vent_frames)

lip_straight_height = LIP_HEIGHT - LIP_CHAMFER
lip = s3d.cylinder("lip", BODY_DIAMETER + 2.0 * LIP_THICKNESS, lip_straight_height)
lip = s3d.at(lip, z=BODY_LENGTH)
lip_bevel = s3d.cone("lip bevel", BODY_DIAMETER + 2.0 * LIP_THICKNESS, LIP_CHAMFER, d2=BODY_DIAMETER + 2.0 * (LIP_THICKNESS - LIP_CHAMFER))
lip_bevel = s3d.at(lip_bevel, z=BODY_LENGTH + lip_straight_height)
s3d.join(body, lip, lip_bevel)

boss = s3d.cylinder("boss", BOSS_RADIUS * 2.0, BOSS_HEIGHT)
boss = s3d.at(boss, z=BODY_LENGTH + LIP_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, BOSS_HOLE_DIAMETER, on=(0, 0), depth=BOSS_HEIGHT + LIP_HEIGHT + WALL_THICKNESS)