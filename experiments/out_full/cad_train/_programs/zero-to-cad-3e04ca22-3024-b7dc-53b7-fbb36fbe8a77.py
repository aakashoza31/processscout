import sand3d as s3d

BASE_WIDTH = 70
BASE_LENGTH = 30
BASE_HEIGHT = 15
BOSS_RADIUS = 12
BOSS_HEIGHT = 10
KEYWAY_WIDTH = 5
KEYWAY_DEPTH = 8
FILLET_RADIUS = 2
KNURL_CYLINDER_RADIUS = 1
KNURL_CYLINDER_DEPTH = 2
KNURL_ROWS = 4
KNURL_COLS = 6
KNURL_SPACING_X = 10
KNURL_SPACING_Y = 6
CUTTER_EXTRA = 2

base = s3d.box("Part", BASE_WIDTH, BASE_LENGTH, BASE_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="side")
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)
keyway = s3d.box("Side keyway", KEYWAY_DEPTH + CUTTER_EXTRA, KEYWAY_WIDTH, KEYWAY_DEPTH)
keyway = s3d.at(keyway, x=BASE_WIDTH / 2 - KEYWAY_DEPTH / 2, z=BASE_HEIGHT - KEYWAY_DEPTH / 2)
s3d.cut(base, keyway)
recess_tool = s3d.cylinder("Knurl recess", 2 * KNURL_CYLINDER_RADIUS, KNURL_CYLINDER_DEPTH + CUTTER_EXTRA)
recess_frames = s3d.grid(KNURL_COLS, KNURL_ROWS, KNURL_SPACING_X, KNURL_SPACING_Y).move(z=BASE_HEIGHT + BOSS_HEIGHT - KNURL_CYLINDER_DEPTH)
s3d.cut(base, s3d.at(recess_tool, on=recess_frames))