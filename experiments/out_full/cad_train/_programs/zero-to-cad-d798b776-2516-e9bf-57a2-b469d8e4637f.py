import sand3d as s3d

OUTER_RADIUS = 30
RECESS_RADIUS = 20
RECESS_DEPTH = 15
WALL_HEIGHT = 10
BASE_HEIGHT = 5
BASE_THICKNESS = 4
FILLET_RADIUS = 2
TAB_WIDTH = 20
TAB_DEPTH = 5
TAB_HEIGHT = 4

base = s3d.cylinder("base", OUTER_RADIUS * 2, BASE_HEIGHT)
wall = s3d.cylinder("wall", OUTER_RADIUS * 2, WALL_HEIGHT)
wall = s3d.at(wall, z=BASE_HEIGHT)
s3d.join(base, wall)
tab = s3d.box("tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT)
tab = s3d.at(tab, y=-BASE_THICKNESS / 2, z=TAB_HEIGHT / 2)
s3d.join(base, tab)
s3d.chamfer(base, FILLET_RADIUS, edges="all", angle=20)