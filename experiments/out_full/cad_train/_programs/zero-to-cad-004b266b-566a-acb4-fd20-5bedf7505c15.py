import sand3d as s3d

LENGTH = 130
WIDTH = 56
PLATE_T = 6
TOTAL_H = 10
CORE_L = 100
TAB_L = 15
TAB_W = 7
HOLE_D = 5
HOLE_X = 122
HOLE_Y = 49
BOSS_H = 4

plate = s3d.box("plate", CORE_L, WIDTH, PLATE_T)
tabs = s3d.at(s3d.box("tab", TAB_L, TAB_W, PLATE_T), on=s3d.grid(2, 2, CORE_L + TAB_L, WIDTH - TAB_W))
s3d.join(plate, tabs)
s3d.hole(plate, HOLE_D, on=s3d.grid(2, 2, HOLE_X, HOLE_Y))
boss_profile = s3d.poly([(-7, -3), (1, -3), (7, 0), (1, 3), (-7, 3)])
boss = s3d.at(s3d.extrude("raised_tab", boss_profile, BOSS_H), z=PLATE_T)
s3d.join(plate, boss)
