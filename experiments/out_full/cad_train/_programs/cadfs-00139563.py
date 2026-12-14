import sand3d as s3d

BASE_WIDTH = 54.89
BASE_HEIGHT = 52.41
BASE_DEPTH = 25.4
BOSS_CENTER_X = 28.06
BOSS_CENTER_Y = -18.92
BOSS_RADIUS = 17.82
BOSS_DEPTH = 25.4
HOLE_LEFT = 24.39
HOLE_RIGHT = 36.95
HOLE_TOP = -11.88
HOLE_BOTTOM = -25.3

part = s3d.box("Part", BASE_WIDTH, BASE_HEIGHT, BASE_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_DEPTH), x=BOSS_CENTER_X - BASE_WIDTH / 2, y=BOSS_CENTER_Y + BASE_HEIGHT / 2, z=BASE_DEPTH)
s3d.join(part, boss)
hole_width = HOLE_RIGHT - HOLE_LEFT
hole_height = HOLE_TOP - HOLE_BOTTOM
hole_tool = s3d.at(s3d.box("hole tool", hole_width, hole_height, BASE_DEPTH + BOSS_DEPTH + 2), x=(HOLE_LEFT + HOLE_RIGHT) / 2 - BASE_WIDTH / 2, y=(HOLE_TOP + HOLE_BOTTOM) / 2 + BASE_HEIGHT / 2, z=-1)
s3d.cut(part, hole_tool)