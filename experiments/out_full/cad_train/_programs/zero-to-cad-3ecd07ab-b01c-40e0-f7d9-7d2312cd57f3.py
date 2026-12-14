import sand3d as s3d
SHEET_LENGTH = 80.0
SHEET_WIDTH = 60.0
SHEET_THICKNESS = 5.0
CHANNEL_LEG_THICKNESS = 3.0
CHANNEL_LEG_WIDTH = 20.0
CHANNEL_LEG_HEIGHT = 15.0
CHAMFER_SIZE = 1.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 12.0
THREAD_DIAMETER = 6.0

base = s3d.box("Base", SHEET_LENGTH, SHEET_WIDTH, SHEET_THICKNESS)
vertical_leg = s3d.at(s3d.box("Vertical leg", CHANNEL_LEG_WIDTH, CHANNEL_LEG_HEIGHT, CHANNEL_LEG_THICKNESS), x=-SHEET_LENGTH / 4 + CHANNEL_LEG_WIDTH / 2, z=SHEET_THICKNESS)
horizontal_leg = s3d.at(s3d.box("Horizontal leg", CHANNEL_LEG_HEIGHT, CHANNEL_LEG_WIDTH, CHANNEL_LEG_THICKNESS), y=-SHEET_WIDTH / 4 + CHANNEL_LEG_WIDTH / 2, z=SHEET_THICKNESS)
s3d.join(base, vertical_leg, horizontal_leg)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
boss_center_x = -SHEET_LENGTH / 4 + CHANNEL_LEG_WIDTH / 2
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_center_x, z=SHEET_THICKNESS + CHANNEL_LEG_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, THREAD_DIAMETER, on=(boss_center_x, 0))