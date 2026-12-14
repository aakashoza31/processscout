import sand3d as s3d

BORE_DIA = 68.6
OUTER_DIA = 100.0
COLLAR_HEIGHT = 30.0
BOSS_HEIGHT = 10.16
WALL_THICKNESS = (OUTER_DIA - BORE_DIA) / 2.0
SET_SCREW_WIDTH = 5.0
SET_SCREW_DEPTH = WALL_THICKNESS - 2.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = WALL_THICKNESS - 1.0
KEYWAY_OFFSET = COLLAR_HEIGHT / 2.0
CHAMFER_SIZE = 8.89
CHAMFER_START_HEIGHT = COLLAR_HEIGHT - CHAMFER_SIZE
CHAMFER_TOP_RADIUS = OUTER_DIA / 2.0 - CHAMFER_SIZE
CUTTER_DEPTH = COLLAR_HEIGHT + 2.0

collar = s3d.cylinder("collar", OUTER_DIA, CHAMFER_START_HEIGHT)
taper = s3d.at(s3d.cone("top chamfer", OUTER_DIA, CHAMFER_SIZE, d2=CHAMFER_TOP_RADIUS * 2), z=CHAMFER_START_HEIGHT)
s3d.join(collar, taper)
s3d.hole(collar, BORE_DIA)
boss_radius = BORE_DIA / 2.0 - WALL_THICKNESS / 2.0
boss = s3d.at(s3d.cylinder("inner boss", boss_radius * 2, BOSS_HEIGHT), x=BORE_DIA / 2.0 - WALL_THICKNESS / 2.0)
s3d.join(collar, boss)
set_screw_center_x = OUTER_DIA / 2.0 - SET_SCREW_DEPTH / 2.0
set_screw = s3d.at(s3d.box("set screw slot", SET_SCREW_DEPTH, CUTTER_DEPTH, SET_SCREW_WIDTH), x=set_screw_center_x, y=-COLLAR_HEIGHT / 2.0, z=(COLLAR_HEIGHT-SET_SCREW_WIDTH)/2.0)
s3d.cut(collar, set_screw)