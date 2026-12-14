import sand3d as s3d
import math

OUTER_DIAMETER = 60.0
KNOB_HEIGHT = 20.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
MOUNT_HOLE_DIAMETER = 3.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 90.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
CHAMFER_DIST = 0.5

body = s3d.cylinder("Knob body", OUTER_DIAMETER, KNOB_HEIGHT)
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, KNOB_HEIGHT + CHAMFER_DIST * 2), x=OUTER_DIAMETER / 2 - SLOT_WIDTH / 2, z=-CHAMFER_DIST)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_DIST, edges="cut")
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=(COUNTERSINK_DIAMETER - MOUNT_HOLE_DIAMETER) / 2 / math.tan(math.radians(COUNTERSINK_ANGLE) / 2) * 2, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=body.face("top"))