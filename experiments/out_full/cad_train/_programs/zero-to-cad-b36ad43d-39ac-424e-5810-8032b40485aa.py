import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_DEPTH = OUTER_DEPTH - 2 * WALL_THICKNESS
INTERIOR_CAVITY_DEPTH = OUTER_HEIGHT - WALL_THICKNESS
RIB_WIDTH = INNER_WIDTH - 10.0
RIB_DEPTH = INNER_DEPTH - 10.0
RIB_HEIGHT = 5.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
BOSS_X_OFFSET = 20.0
BOSS_Y_OFFSET = 10.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 4.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_DEPTH = 5.0
MOUNT_SPACING_X = INNER_WIDTH - 5.0
MOUNT_SPACING_Y = INNER_DEPTH - 5.0

# Octagonal footprint: only the four vertical corners are clipped.
enclosure = s3d.extrude("enclosure", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, chamfer=CHAMFER_SIZE), OUTER_HEIGHT)
cavity = s3d.at(s3d.box("cavity", INNER_WIDTH, INNER_DEPTH, INTERIOR_CAVITY_DEPTH), z=WALL_THICKNESS)
s3d.cut(enclosure, cavity)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(enclosure, rib)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=BOSS_X_OFFSET, y=BOSS_Y_OFFSET, z=WALL_THICKNESS)
s3d.join(enclosure, boss)
# Counterbore is blind in the top of the boss.
s3d.hole(enclosure, COUNTERBORE_DIAMETER, on=(BOSS_X_OFFSET, BOSS_Y_OFFSET), depth=COUNTERBORE_DEPTH, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
# The mount bores start at the enclosure top, not the floor of the cavity.
s3d.hole(enclosure, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Y), depth=MOUNT_HOLE_DEPTH)
