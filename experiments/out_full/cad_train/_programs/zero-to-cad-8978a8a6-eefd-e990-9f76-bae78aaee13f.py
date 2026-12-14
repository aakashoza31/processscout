import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
HEIGHT = 30
RIB_HEIGHT = 10
RIB_THICKNESS = 4
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
TOP_HOLE_DIAMETER = 10
TOP_HOLE_COUNT = 4
TOP_HOLE_PITCH = 30
GROOVE_DIAMETER = 20
GROOVE_WIDTH = 2
GROOVE_OFFSET_FROM_TOP = 5
BOSS_DIAMETER = 12
BOSS_HEIGHT = 5

housing = s3d.cylinder("Housing", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT), x=OUTER_DIAMETER / 2 - WALL_THICKNESS, z=0)
s3d.join(housing, rib)
s3d.hole(housing, TOP_HOLE_DIAMETER, on=s3d.ring(TOP_HOLE_COUNT, TOP_HOLE_PITCH))
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(housing, boss)
s3d.fillet(housing, FILLET_RADIUS, edges="top")
s3d.chamfer(housing, CHAMFER_DISTANCE, edges="bottom")