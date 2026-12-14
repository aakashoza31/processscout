import sand3d as s3d

LENGTH = 80.0
TOTAL_HEIGHT = 40.0
FULL_WIDTH = 60.0
MAIN_WIDTH = 30.0
WALL_THICKNESS = 4.0
CAVITY_WIDTH = MAIN_WIDTH - 2 * WALL_THICKNESS
WEB_THICKNESS_BOTTOM = 5.0
WEB_THICKNESS_TOP = 3.0
STEP_HEIGHT = 20.0
LIP1_WIDTH = 8.0
LIP2_WIDTH = 5.0
LIP_GAP = 2.0
LIP1_HEIGHT = TOTAL_HEIGHT * 0.4
LIP2_HEIGHT = TOTAL_HEIGHT * 0.35
CHAMFER_SIZE = 2.0
TOP_WEB_HEIGHT = TOTAL_HEIGHT - 2 * WALL_THICKNESS - STEP_HEIGHT

base = s3d.extrude("Parametric channel", s3d.rect(FULL_WIDTH, TOTAL_HEIGHT), LENGTH)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.pocket(base, s3d.rect(CAVITY_WIDTH, TOTAL_HEIGHT - 2 * WALL_THICKNESS), depth=LENGTH, on=base.face("top"))
bottom_web = s3d.at(s3d.box("bottom web", WEB_THICKNESS_BOTTOM, STEP_HEIGHT, LENGTH), y=WALL_THICKNESS + STEP_HEIGHT / 2)
top_web = s3d.at(s3d.box("top web", WEB_THICKNESS_TOP, TOP_WEB_HEIGHT, LENGTH), y=WALL_THICKNESS + STEP_HEIGHT + TOP_WEB_HEIGHT / 2)
lip1 = s3d.at(s3d.box("lip 1", LIP1_WIDTH, LIP1_HEIGHT, LENGTH), x=WEB_THICKNESS_BOTTOM / 2 + LIP1_WIDTH / 2, y=TOTAL_HEIGHT / 2)
lip1_mirror = s3d.transform(s3d.copy(lip1), mirror="x")
lip2_x = WEB_THICKNESS_BOTTOM / 2 + LIP1_WIDTH + LIP_GAP + LIP2_WIDTH / 2
lip2 = s3d.at(s3d.box("lip 2", LIP2_WIDTH, LIP2_HEIGHT, LENGTH), x=lip2_x, y=TOTAL_HEIGHT / 2)
lip2_mirror = s3d.transform(s3d.copy(lip2), mirror="x")
s3d.join(base, bottom_web, top_web, lip1, lip1_mirror, lip2, lip2_mirror)
