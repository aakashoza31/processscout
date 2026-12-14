import sand3d as s3d

OUTER_RADIUS = 6.0
INNER_RADIUS = 3.0
LOWER_BOSS_HEIGHT = 6.0
MAIN_LENGTH = 100.0
MAIN_OFFSET = 25.0
TOP_BORE_DEPTH = 14.0
SIDE_HOLE_RADIUS = 1.5
SIDE_HOLE_HEIGHT = 94.0
CHAMFER_WIDTH = 0.5

body = s3d.at(s3d.cylinder("Body", OUTER_RADIUS * 2, MAIN_LENGTH), z=LOWER_BOSS_HEIGHT)
boss = s3d.cylinder("LowerBoss", INNER_RADIUS * 2, LOWER_BOSS_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, INNER_RADIUS * 2, depth=TOP_BORE_DEPTH, on=s3d.Frame((0, 0, MAIN_LENGTH + LOWER_BOSS_HEIGHT)))
side_tool = s3d.at(s3d.cylinder("SideHole", SIDE_HOLE_RADIUS * 2, OUTER_RADIUS * 2 + 2), z=SIDE_HOLE_HEIGHT - (MAIN_OFFSET - LOWER_BOSS_HEIGHT), rx=90)
s3d.cut(body, side_tool)
s3d.chamfer(body, CHAMFER_WIDTH, angle=30)
