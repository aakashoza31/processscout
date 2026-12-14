import sand3d as s3d
OUTER_RADIUS = 50
THICKNESS = 10
CHAMFER = 1
BOSS_RADIUS = 10
BOSS_HEIGHT = 8
BOSS_HOLE_RADIUS = 3
HOLE_RADIUS = 4
HOLE_PITCH = 20
MARGIN = 5
base = s3d.at(s3d.extrude("Base", s3d.polygon(8, 2 * OUTER_RADIUS), THICKNESS), z=BOSS_HEIGHT)
s3d.chamfer(base, CHAMFER, edges="side")
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, 2 * BOSS_HOLE_RADIUS)
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.grid(5, 5, HOLE_PITCH, HOLE_PITCH).move(x=-5, y=-5))