import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 8.0
LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 15.0
HOLE_DIA = 6.0
HOLE_SPACING = 20.0
CHAMFER_SIZE = 1.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.cylinder("body", OUTER_DIAMETER, LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
pocket = s3d.at(s3d.box("pocket", POCKET_DEPTH + WALL_THICKNESS, POCKET_WIDTH, POCKET_HEIGHT), x=outer_radius - WALL_THICKNESS - POCKET_DEPTH / 2, z=LENGTH / 2 - POCKET_HEIGHT / 2)
s3d.cut(body, pocket)
side = s3d.Frame((outer_radius, 0, LENGTH / 2), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIA, depth=POCKET_DEPTH - 2.0, on=s3d.grid(1, 3, 0, HOLE_SPACING).move(x=outer_radius, z=LENGTH / 2).turn(ry=90))
boss = s3d.at(s3d.extrude("boss cut", s3d.circle(BOSS_DIA), BOSS_HEIGHT), on=s3d.Frame((outer_radius - WALL_THICKNESS - POCKET_DEPTH / 2, 0, LENGTH / 2 - POCKET_HEIGHT / 2 + BOSS_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(body, boss)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom", angle=30)
