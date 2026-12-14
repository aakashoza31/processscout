import sand3d as s3d

OUTER_DIAMETER = 60
WALL_THICKNESS = 5
HOUSING_HEIGHT = 25
CENTRAL_HOLE_DIA = 10
CHAMFER_SIZE = 1
TAB_WIDTH = 30
TAB_HEIGHT = 4
SLOT_WIDTH = 10
SLOT_DEPTH = WALL_THICKNESS
BOSS_RADIUS_FACTOR = 0.4

outer = s3d.cylinder("housing", OUTER_DIAMETER, HOUSING_HEIGHT)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, HOUSING_HEIGHT), z=0)
s3d.join(outer, tab)
s3d.hole(outer, CENTRAL_HOLE_DIA)
s3d.chamfer(outer, CHAMFER_SIZE, edges="all")
slot = s3d.at(s3d.box("slot tool", SLOT_WIDTH, OUTER_DIAMETER, SLOT_DEPTH), z=HOUSING_HEIGHT-SLOT_DEPTH)
s3d.cut(outer, slot)
boss_radius = (OUTER_DIAMETER/2-WALL_THICKNESS)*BOSS_RADIUS_FACTOR
boss_height = HOUSING_HEIGHT-2*WALL_THICKNESS
boss = s3d.at(s3d.cylinder("boss", boss_radius*2, boss_height), z=WALL_THICKNESS)
s3d.join(outer, boss)