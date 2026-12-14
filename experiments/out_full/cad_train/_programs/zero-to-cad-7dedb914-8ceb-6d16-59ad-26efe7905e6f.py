import sand3d as s3d
import math
PIN_DIAMETER = 10.0
PIN_LENGTH = 40.0
HEAD_DIAMETER = 30.0
HEAD_HEIGHT = 15.0
DRAFT_ANGLE_DEG = 5.0
SIDE_FILLET = 1.0
CONICAL_DEPTH = 4.0
CONICAL_BOTTOM_RADIUS = 4.0
CONICAL_TOP_RADIUS = 2.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_LENGTH = 12.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_OFFSET = 8.0
OUTER_RADIUS = HEAD_DIAMETER / 2
BOTTOM_RADIUS = OUTER_RADIUS - HEAD_HEIGHT * math.tan(math.radians(DRAFT_ANGLE_DEG))
HEAD_ORIGIN_Z = PIN_LENGTH - 0.5
HEAD_TOP_Z = HEAD_ORIGIN_Z + HEAD_HEIGHT
MOUNT_RADIUS = OUTER_RADIUS - MOUNT_HOLE_OFFSET
BOOLEAN_EXTRA_DEPTH = SIDE_FILLET + 1.0
VENT_DEPTH = HEAD_HEIGHT / 3
part = s3d.cylinder("pin", PIN_DIAMETER, PIN_LENGTH)
head = s3d.extrude("head", s3d.circle(2 * BOTTOM_RADIUS), HEAD_HEIGHT, taper=-DRAFT_ANGLE_DEG)
head = s3d.at(head, z=HEAD_ORIGIN_Z)
part = s3d.join(part, head)
countersink = s3d.cone("countersink", 2 * CONICAL_BOTTOM_RADIUS, CONICAL_DEPTH, d2=2 * CONICAL_TOP_RADIUS)
countersink = s3d.at(countersink, z=HEAD_TOP_Z - CONICAL_DEPTH)
part = s3d.cut(part, countersink)
part = s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_RADIUS).move(z=HEAD_TOP_Z))
part = s3d.fillet(part, SIDE_FILLET)
slot = s3d.extrude("vent_slot", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_LENGTH), VENT_DEPTH + BOOLEAN_EXTRA_DEPTH)
slot = s3d.at(slot, z=HEAD_TOP_Z - VENT_DEPTH)
part = s3d.cut(part, slot)