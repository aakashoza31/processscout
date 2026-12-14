import sand3d as s3d
import math

BASE_RADIUS = 25.0
ARM_LENGTH = 40.0
ARM_WIDTH = 20.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 8.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = BASE_RADIUS - 5.0
SET_SCREW_HOLE_DIAMETER = 3.0

body = s3d.extrude("body", s3d.circle(BASE_RADIUS * 2), ARM_LENGTH, taper=-math.degrees(math.atan(ARM_WIDTH / ARM_LENGTH)))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS), depth=ARM_LENGTH + 2 * CHAMFER_DIST)
side_hole = s3d.at(s3d.cylinder("set_screw_tool", SET_SCREW_HOLE_DIAMETER, 2 * (BASE_RADIUS + ARM_WIDTH)), x=BASE_RADIUS + ARM_WIDTH / 2, z=ARM_LENGTH / 2, rx=90)
s3d.cut(body, side_hole)
slot_tool = s3d.at(s3d.box("slot_tool", SLOT_DEPTH, 2 * (BASE_RADIUS + ARM_WIDTH), SLOT_WIDTH), x=BASE_RADIUS + ARM_WIDTH / 2, y=-(BASE_RADIUS + ARM_WIDTH), z=ARM_LENGTH / 2)
s3d.cut(body, slot_tool)
