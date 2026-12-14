import sand3d as s3d

PLATE_WIDTH = 55.0
PLATE_HEIGHT = 65.0
CORNER_RADIUS = 3.0
PLATE_THICKNESS = 1.6
HOLE_RADIUS = 1.5
HOLE_INSET = 3.0
MAIN_BOSS_WIDTH = 14.0
MAIN_BOSS_DEPTH = 22.0
MAIN_BOSS_HEIGHT = 7.0
MAIN_BOSS_X = 24.0
MAIN_BOSS_Y = -10.0
SIDE_BOSS_WIDTH = 5.5
SIDE_BOSS_DEPTH = 8.0
SIDE_BOSS_HEIGHT = 2.5
SIDE_BOSS_X = -1.5
SIDE_BOSS_Y = 51.0
UNDERSIDE_TAB_WIDTH = 11.0
UNDERSIDE_TAB_DEPTH = 15.0
UNDERSIDE_TAB_HEIGHT = 1.0
UNDERSIDE_TAB_X = 22.0
UNDERSIDE_TAB_Y = -2.5

part = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
part = s3d.at(part, x=0.75, y=5.0, z=1.0)
s3d.hole(part, HOLE_RADIUS * 2, on=[(-24.75, -24.5), (24.75, -24.5), (24.75, 34.5), (-24.75, 34.5)])
main_boss = s3d.box("main boss", MAIN_BOSS_WIDTH, MAIN_BOSS_DEPTH, MAIN_BOSS_HEIGHT)
main_boss = s3d.at(main_boss, x=4.25, y=-26.5, z=2.6)
side_boss = s3d.box("side boss", SIDE_BOSS_WIDTH, SIDE_BOSS_DEPTH, SIDE_BOSS_HEIGHT)
side_boss = s3d.at(side_boss, x=-25.5, y=27.5, z=2.6)
tab = s3d.box("underside tab", UNDERSIDE_TAB_WIDTH, UNDERSIDE_TAB_DEPTH, UNDERSIDE_TAB_HEIGHT)
tab = s3d.at(tab, x=0.75, y=-22.5, z=0.0)
s3d.join(part, main_boss, side_boss, tab)