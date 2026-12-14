import sand3d as s3d

OUTER_DIAMETER = 80.0
SPACER_HEIGHT = 15.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 4.0
SHELL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
HOLE_COUNT = 6
HOLE_RADIUS_OFFSET = 0.0

outer_radius = OUTER_DIAMETER / 2
boss_radius = BOSS_DIAMETER / 2
groove_outer_radius = outer_radius - 3.0
groove_inner_radius = groove_outer_radius - GROOVE_WIDTH
hole_circle_radius = (boss_radius + groove_outer_radius) / 2 if HOLE_RADIUS_OFFSET == 0 else HOLE_RADIUS_OFFSET

spacer = s3d.cylinder("spacer", OUTER_DIAMETER, SPACER_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=SPACER_HEIGHT)
s3d.join(spacer, boss)

groove_outer = s3d.at(s3d.cylinder("groove outer", 2 * groove_outer_radius, GROOVE_DEPTH), z=SPACER_HEIGHT - GROOVE_DEPTH)
groove_inner = s3d.at(s3d.cylinder("groove keep", 2 * groove_inner_radius, GROOVE_DEPTH), z=SPACER_HEIGHT - GROOVE_DEPTH)
groove_ring = s3d.cut(groove_outer, groove_inner)
s3d.cut(spacer, groove_ring)

cavity_height = SPACER_HEIGHT - 2 * SHELL_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, cavity_height), z=SHELL_THICKNESS)
s3d.cut(spacer, cavity)
s3d.hole(spacer, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, hole_circle_radius))
s3d.chamfer(spacer, CHAMFER_SIZE, angle=30)
