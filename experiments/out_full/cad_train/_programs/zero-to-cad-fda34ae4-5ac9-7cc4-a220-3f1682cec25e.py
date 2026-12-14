import sand3d as s3d

OUTER_RADIUS = 40.0
WALL_THICKNESS = 5.0
HEIGHT = 20.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 6.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 5.0
TAB_THICKNESS = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 8.0
CHAMFER_DISTANCE = 1.0

shell = s3d.cylinder("Perforated guard", 2 * OUTER_RADIUS, HEIGHT)
cavity_depth = HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("Shell cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), cavity_depth), z=WALL_THICKNESS)
s3d.cut(shell, cavity)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.join(shell, boss)
tab = s3d.extrude("Tab", s3d.rect(TAB_WIDTH, TAB_THICKNESS, chamfer=CHAMFER_DISTANCE), TAB_HEIGHT)
s3d.at(tab, z=HEIGHT)
s3d.join(shell, tab)
s3d.hole(shell, HOLE_DIAMETER, on=s3d.grid(8, 8, HOLE_SPACING, HOLE_SPACING))