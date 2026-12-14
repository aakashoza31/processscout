import sand3d as s3d

OUTER_DIA_TOP = 80
INNER_DIA_TOP = 40
OUTER_DIA_BOTTOM = 70
INNER_DIA_BOTTOM = 30
HEIGHT = 20
HOLE_DIA = 20
HOLE_DEPTH = 15
FILLET_RADIUS = 2
MOUNT_HOLE_DIA = 5
MOUNT_SPACING = 30
POCKET_WIDTH = 20
POCKET_DEPTH = 4
BOSS_RADIUS = 10
BOSS_HEIGHT = 5

body = s3d.extrude("Tapered annular body", s3d.circle(OUTER_DIA_BOTTOM), HEIGHT, taper=-14.036)
inner = s3d.extrude("Central opening cutter", s3d.circle(INNER_DIA_BOTTOM), HEIGHT + 2 * FILLET_RADIUS, taper=-14.036, on=s3d.Frame((0, 0, -FILLET_RADIUS)))
s3d.cut(body, inner)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_SPACING, MOUNT_SPACING))
boss = s3d.cylinder("Top boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.at(boss, z=HEIGHT)
s3d.join(body, boss)
s3d.chamfer(body, FILLET_RADIUS, edges="top", angle=30)
