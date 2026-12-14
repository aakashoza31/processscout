import sand3d as s3d

WIDTH = 70.0
DEPTH = 50.0
THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 4.0
FILLET_RADIUS = 1.5
RIM_THICKNESS = 3.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_OFFSET = 10.0
CHAMFER = 0.8

base = s3d.extrude("ZSpacer", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), THICKNESS)
recess = s3d.box("recess", WIDTH - 2 * RIM_THICKNESS, DEPTH - 2 * RIM_THICKNESS, RIM_THICKNESS)
recess = s3d.at(recess, z=THICKNESS - RIM_THICKNESS)
s3d.cut(base, recess)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.fillet(boss, FILLET_RADIUS, edges="top bottom")
boss = s3d.at(boss, z=0)
s3d.join(base, boss)
s3d.hole(base, COUNTERBORE_DIAMETER, on=(0, 0), cbore=(COUNTERBORE_DIAMETER * 1.5, COUNTERBORE_DEPTH))
mounting = s3d.grid(2, 2, WIDTH - 2 * MOUNTING_HOLE_OFFSET, DEPTH - 2 * MOUNTING_HOLE_OFFSET)
s3d.hole(base, MOUNTING_HOLE_DIA, depth=THICKNESS + RIM_THICKNESS, on=mounting.move(z=BOSS_HEIGHT - (THICKNESS + RIM_THICKNESS)))