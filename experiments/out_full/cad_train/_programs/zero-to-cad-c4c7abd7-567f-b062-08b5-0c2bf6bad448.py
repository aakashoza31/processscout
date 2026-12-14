import sand3d as s3d

SPACER_WIDTH = 60.0
SPACER_DEPTH = 30.0
BASE_THICKNESS = 10.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 15.0
VENT_LENGTH = 12.0
VENT_WIDTH = 4.0
VENT_SPACING = 8.0
VENT_ROWS = 2
VENT_COLUMNS = 3
CHAMFER_DISTANCE = 1.0
TOP_CHAMFER = 0.8

spacer = s3d.box("Spacer", SPACER_WIDTH, SPACER_DEPTH, BASE_THICKNESS)
s3d.chamfer(spacer, CHAMFER_DISTANCE, edges="bottom")
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.chamfer(boss, TOP_CHAMFER, edges="top")
s3d.join(spacer, boss)
vent_depth = BASE_THICKNESS * 0.9 + BASE_THICKNESS
vent_tool = s3d.box("Vent cutter", VENT_WIDTH, VENT_LENGTH, vent_depth)
vent_tool = s3d.at(vent_tool, z=BASE_THICKNESS * 0.1)
vent_frames = s3d.grid(2, VENT_ROWS, SPACER_WIDTH - 2 * VENT_SPACING, VENT_LENGTH + VENT_SPACING).move(y=SPACER_DEPTH / 2 - VENT_SPACING - VENT_LENGTH / 2 + BASE_THICKNESS * 0.2)
s3d.cut(spacer, s3d.at(vent_tool, on=vent_frames))