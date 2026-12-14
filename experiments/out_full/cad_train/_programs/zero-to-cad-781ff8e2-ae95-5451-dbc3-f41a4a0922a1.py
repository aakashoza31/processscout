import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
ARM_LENGTH = 80.0
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 6.0
SLOT_WIDTH = 20.0
SLOT_DEPTH = WALL_THICKNESS * 0.6
BOSS_RADIUS = INNER_RADIUS * 0.8
BOSS_HEIGHT = 10.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 30.0
RIB_LENGTH = ARM_LENGTH * 0.4
RIB_OFFSET = ARM_LENGTH * 0.3

X_ORIGIN = (OUTER_RADIUS + BOSS_RADIUS - OUTER_RADIUS) / 2
base = s3d.tube("annular base", OUTER_RADIUS * 2, INNER_RADIUS * 2, ARM_LENGTH)
base = s3d.at(base, x=-X_ORIGIN)
s3d.cut(base, s3d.at(s3d.box("slot cutter", SLOT_DEPTH, SLOT_WIDTH, SLOT_WIDTH), x=OUTER_RADIUS - SLOT_DEPTH / 2 - X_ORIGIN, z=ARM_LENGTH / 2 - SLOT_WIDTH / 2))
s3d.hole(base, HOLE_DIAMETER, depth=ARM_LENGTH * 1.5, on=s3d.Frame(( (INNER_RADIUS + OUTER_RADIUS) / 2 - X_ORIGIN, 0, ARM_LENGTH / 3), normal=(0, 1, 0)))
s3d.hole(base, HOLE_DIAMETER, depth=ARM_LENGTH * 1.5, on=s3d.Frame(((INNER_RADIUS + OUTER_RADIUS) / 2 - X_ORIGIN, 0, 2 * ARM_LENGTH / 3), normal=(0, 1, 0)))
boss_frame = s3d.Frame((OUTER_RADIUS + BOSS_RADIUS / 2 - X_ORIGIN, 0, ARM_LENGTH * 0.1), normal=(0, 1, 0))
boss = s3d.extrude("side boss", s3d.circle(BOSS_RADIUS * 2), BOSS_HEIGHT, on=boss_frame)
s3d.chamfer(boss, CHAMFER_DIST, angle=30)
s3d.join(base, boss)
rib = s3d.at(s3d.box("reinforcing rib", RIB_THICKNESS, RIB_LENGTH, RIB_WIDTH), x=INNER_RADIUS - RIB_THICKNESS / 2 - X_ORIGIN, y=0, z=RIB_OFFSET - RIB_WIDTH / 2)
s3d.join(base, rib)