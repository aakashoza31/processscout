import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
BOX_HEIGHT = 60.0
TOP_CLEARANCE = 2.0
TAB_COUNT = 4
TAB_WIDTH = 12.0
TAB_HEIGHT = 20.0
TAB_RADIAL_DEPTH = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0

box = s3d.cylinder("JunctionBox", OUTER_DIAMETER, BOX_HEIGHT)
s3d.pocket(box, s3d.circle(OUTER_DIAMETER - 2 * WALL_THICKNESS), depth=BOX_HEIGHT - TOP_CLEARANCE, on=box.face("bottom"))
tab = s3d.box("KnockoutTabCut", TAB_WIDTH, TAB_RADIAL_DEPTH, TAB_HEIGHT)
tab = s3d.at(tab, y=-TAB_RADIAL_DEPTH / 2)
tabs = s3d.at(tab, on=s3d.ring(TAB_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2))
s3d.cut(box, tabs)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BOX_HEIGHT)
s3d.join(box, boss)