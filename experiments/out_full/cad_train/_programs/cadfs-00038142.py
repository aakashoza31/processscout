import sand3d as s3d

MAIN_WIDTH = 34.925
MAIN_DEPTH = 47.625
MAIN_HEIGHT = 18.034
OUTER_WIDTH = 42.16
OUTER_DEPTH = 52.97
OUTER_HEIGHT = MAIN_HEIGHT + 2.54 * 2
CAVITY_DEPTH = 10.33
TAB_WIDTH = 6.26
TAB_DEPTH = 1.25
TAB_HEIGHT = 0.635
TAB_FILLET = 0.82
SIDE_RECESS_WIDTH = 12.78
SIDE_RECESS_HEIGHT = 8.64
SIDE_RECESS_DEPTH = 2.85

body = s3d.box("Parametric enclosure", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("Front cavity tool", MAIN_WIDTH, CAVITY_DEPTH + 0.02, MAIN_HEIGHT), y=OUTER_DEPTH / 2 - CAVITY_DEPTH / 2 + 0.01, z=(OUTER_HEIGHT - MAIN_HEIGHT) / 2)
s3d.cut(body, cavity)
tab_y = OUTER_DEPTH / 2 - TAB_DEPTH / 2 - 0.18
tab = s3d.box("Inner tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT)
tab = s3d.at(tab, y=tab_y, z=(OUTER_HEIGHT - MAIN_HEIGHT) / 2 - TAB_HEIGHT)
tab = s3d.fillet(tab, TAB_FILLET)
s3d.join(body, tab)
recess_z = (5.72 + 14.36) / 2 - MAIN_HEIGHT / 2
recess_x = -MAIN_WIDTH / 2 + SIDE_RECESS_DEPTH / 2
recess = s3d.at(s3d.box("Side recess tool", SIDE_RECESS_DEPTH, SIDE_RECESS_WIDTH, SIDE_RECESS_HEIGHT), x=recess_x, z=OUTER_HEIGHT / 2 + recess_z - SIDE_RECESS_HEIGHT / 2)
s3d.cut(body, recess)