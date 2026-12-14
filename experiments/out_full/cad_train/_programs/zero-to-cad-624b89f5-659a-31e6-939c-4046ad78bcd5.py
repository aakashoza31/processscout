import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
TOTAL_LENGTH = 70
PLATE_WIDTH = 50
PLATE_HEIGHT = 30
PLATE_RECESS_DEPTH = 8
HOLE_DIAMETER = 5
HOLE_MARGIN = 10
CHAMFER_DISTANCE = 1
FILLET_RADIUS = 2
KEY_SLOT_WIDTH = 25
KEY_SLOT_HEIGHT = 10
RIB_WIDTH = 30
RIB_THICKNESS = 5
RIB_DEPTH = 5
BOSS_DIAMETER = 12
BOSS_HEIGHT = 12

housing = s3d.cylinder("Housing", OUTER_DIAMETER, TOTAL_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, TOTAL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
recess_depth = PLATE_RECESS_DEPTH + WALL_THICKNESS
recess = s3d.at(s3d.box("Plate recess", PLATE_WIDTH, PLATE_HEIGHT, recess_depth), z=TOTAL_LENGTH - recess_depth)
s3d.cut(housing, recess)
s3d.hole(housing, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_MARGIN, PLATE_HEIGHT - 2 * HOLE_MARGIN))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(housing, boss)
s3d.chamfer(housing, FILLET_RADIUS, edges="top", angle=30)
