import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_DEPTH = 40.0
HEIGHT = 20.0
WALL_THICKNESS = 4.0
RIM_FILLET = 2.0
CHAMFER = 1.0
BOSS_RADIUS = 3.0
BOSS_HEIGHT = 6.0
BOSS_GRID_X = 3
BOSS_GRID_Y = 2
BOSS_SPACING_X = 20.0
BOSS_SPACING_Y = 15.0

base = s3d.extrude("XMountSocket", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=RIM_FILLET), HEIGHT)
s3d.chamfer(base, CHAMFER, edges="bottom")
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
bosses = s3d.at(boss, on=s3d.grid(BOSS_GRID_X, BOSS_GRID_Y, BOSS_SPACING_X, BOSS_SPACING_Y), z=HEIGHT)
s3d.join(base, bosses)