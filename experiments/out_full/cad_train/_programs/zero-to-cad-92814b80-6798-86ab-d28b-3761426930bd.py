import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 50.0
COVER_DEPTH = 20.0
WALL_THICKNESS = 2.0
VENT_WIDTH = 40.0
VENT_HEIGHT = 10.0
VENT_FILLET = 1.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 15.0
TAB_DEPTH = 6.0

body = s3d.box("Sensor cover", COVER_WIDTH, COVER_HEIGHT, COVER_DEPTH)
cavity = s3d.box("Cavity cutter", COVER_WIDTH - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS, COVER_DEPTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
vent = s3d.box("Vent cutter", VENT_WIDTH, VENT_HEIGHT, WALL_THICKNESS * 2)
vent = s3d.at(vent, z=COVER_DEPTH - WALL_THICKNESS)
s3d.cut(body, vent)
tab = s3d.box("Rear mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH)
tab = s3d.at(tab, z=-TAB_DEPTH)
s3d.join(body, tab)
s3d.fillet(body, VENT_FILLET, edges="top")