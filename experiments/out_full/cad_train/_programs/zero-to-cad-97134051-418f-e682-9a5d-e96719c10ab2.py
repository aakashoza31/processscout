import sand3d as s3d

OUTER_SIZE = 80.0
OUTER_HEIGHT = 15.0
WALL_THICKNESS = 2.0
CORNER_RADIUS = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
CHAMFER_SIZE = 4.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_OFFSET = 15.0

INNER_SHELL_SIZE = OUTER_SIZE - 2 * WALL_THICKNESS
RIB_OUTER_SIZE = INNER_SHELL_SIZE + 2 * RIB_WIDTH

base = s3d.extrude("base", s3d.rect(OUTER_SIZE, OUTER_SIZE, chamfer=CHAMFER_SIZE), OUTER_HEIGHT)
cavity = s3d.extrude("cavity", s3d.rect(INNER_SHELL_SIZE, INNER_SHELL_SIZE, chamfer=CHAMFER_SIZE), OUTER_HEIGHT + RIB_HEIGHT + WALL_THICKNESS, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(base, cavity)

boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=OUTER_HEIGHT)
s3d.join(base, boss)

rib_outer = s3d.extrude("rib_outer", s3d.rect(RIB_OUTER_SIZE, RIB_OUTER_SIZE, chamfer=CHAMFER_SIZE), RIB_HEIGHT, on=s3d.Frame((0, 0, OUTER_HEIGHT)))
rib_inner = s3d.extrude("rib_inner", s3d.rect(INNER_SHELL_SIZE, INNER_SHELL_SIZE, chamfer=CHAMFER_SIZE), RIB_HEIGHT + 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, OUTER_HEIGHT - WALL_THICKNESS)))
s3d.cut(rib_outer, rib_inner)
s3d.join(base, rib_outer)

s3d.hole(base, MOUNTING_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNTING_HOLE_OFFSET, 2 * MOUNTING_HOLE_OFFSET))