import sand3d as s3d

OUTER_DIAMETER = 60
LENGTH = 80
WALL_THICKNESS = 5
SLOT_WIDTH = 4
SLOT_LENGTH = 30
SLOT_DEPTH = WALL_THICKNESS + 1
NUM_SLOTS = 6
FILLET_RADIUS = 0.7
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_SPACING = 30
MOUNT_HOLE_DEPTH = 5
TAPER_START_RADIUS = 20
TAPER_END_RADIUS = 25
TAPER_LENGTH = 70

shell = s3d.cylinder("housing", OUTER_DIAMETER, LENGTH)
cavity = s3d.cone("tapered_cavity", TAPER_LENGTH * 2, TAPER_END_RADIUS, d2=TAPER_START_RADIUS * 2)
upper_cavity = s3d.at(s3d.cylinder("upper_cavity", TAPER_END_RADIUS * 2, LENGTH - TAPER_LENGTH), z=TAPER_END_RADIUS)
s3d.join(cavity, upper_cavity)
s3d.cut(shell, cavity)
s3d.hole(shell, MOUNT_HOLE_DIA, depth=MOUNT_HOLE_DEPTH, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING).move(z=LENGTH))
boss = s3d.at(s3d.cylinder("boss", 16, 5), z=LENGTH)
s3d.join(shell, boss)