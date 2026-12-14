import sand3d as s3d

OUTER_RADIUS = 45.0
SHELL_THICKNESS = 3.0
TOTAL_HEIGHT = 20.0
FILLET_RADIUS = 0.8
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 15.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_LENGTH = 30.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 5.0
POCKET_WIDTH = 20.0
POCKET_LENGTH = 12.0
POCKET_DEPTH = 4.0
FLANGE_EXTRA = 5.0
FLANGE_HEIGHT = 2.0

part = s3d.cylinder("housing", 2 * OUTER_RADIUS, TOTAL_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", 2 * (OUTER_RADIUS - SHELL_THICKNESS), TOTAL_HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(part, cavity)
s3d.fillet(part, FILLET_RADIUS, edges="all")
flange = s3d.tube("flange", 2 * (OUTER_RADIUS + FLANGE_EXTRA), 2 * OUTER_RADIUS, FLANGE_HEIGHT)
s3d.join(part, flange)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=TOTAL_HEIGHT)
s3d.join(part, boss)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=part.face("top"))
vent = s3d.at(s3d.box("vent", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, TOTAL_HEIGHT + SHELL_THICKNESS), x=-OUTER_RADIUS + VENT_SLOT_WIDTH / 2, z=0)
s3d.cut(part, vent)