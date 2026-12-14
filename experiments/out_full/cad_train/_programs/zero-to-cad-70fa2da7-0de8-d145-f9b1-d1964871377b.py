import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_HEIGHT = 30.0
RAIL_THICKNESS = 8.0
WALL_THICKNESS = 2.0
CAVITY_RADIUS = 8.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_LENGTH = 20.0
TAB_CHAMFER = 0.8

rail = s3d.box("rail", RAIL_THICKNESS, RAIL_LENGTH, RAIL_HEIGHT)
inner = s3d.at(s3d.box("shell cutter", RAIL_THICKNESS - 2 * WALL_THICKNESS, RAIL_LENGTH - 2 * WALL_THICKNESS, RAIL_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(rail, inner)
cavity = s3d.cylinder("cavity cutter", 2 * CAVITY_RADIUS, RAIL_LENGTH + 2)
cavity = s3d.at(cavity, rx=90, z=RAIL_HEIGHT / 2)
s3d.cut(rail, cavity)
tab = s3d.box("mounting tab", TAB_HEIGHT, TAB_LENGTH, TAB_WIDTH)
tab = s3d.chamfer(tab, TAB_CHAMFER)
tabs = s3d.at(s3d.copy(tab), on=[s3d.Frame((-(RAIL_THICKNESS / 2 + TAB_HEIGHT / 2), 0, RAIL_HEIGHT / 2 - TAB_WIDTH / 2)), s3d.Frame((RAIL_THICKNESS / 2 + TAB_HEIGHT / 2, 0, RAIL_HEIGHT / 2 - TAB_WIDTH / 2))])
s3d.join(rail, tabs)