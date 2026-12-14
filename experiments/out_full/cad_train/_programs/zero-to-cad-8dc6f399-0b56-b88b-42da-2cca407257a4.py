import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
VENT_HOLE_DIAMETER = 10.0
VENT_HOLE_COUNT = 3
FILLET_SIZE_HOLE = 0.6
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 10.0
RIB_COUNT = 6

base = s3d.cylinder("Base", OUTER_DIAMETER, HEIGHT)
cavity_depth = HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, cavity_depth), z=WALL_THICKNESS)
s3d.cut(base, cavity)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(base, boss)
hole_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS - VENT_HOLE_DIAMETER / 2 - 2.0
s3d.hole(base, VENT_HOLE_DIAMETER, depth=HEIGHT + 2 * WALL_THICKNESS, on=s3d.ring(VENT_HOLE_COUNT, hole_radius))
s3d.fillet(base, FILLET_SIZE_HOLE, edges="all")
rib_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
ribs = s3d.at(s3d.box("Underside rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius), z=-RIB_THICKNESS)
s3d.join(base, ribs)