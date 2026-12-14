import sand3d as s3d

OUTER_DIAMETER = 80.0
COVER_THICKNESS = 8.0
RIM_THICKNESS = 5.0
RIM_HEIGHT = 6.0
FILLET_RADIUS = 2.0
VENT_SLOT_WIDTH = 10.0
VENT_SLOT_HEIGHT = 30.0
VENT_SPACING = 20.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_RADIUS = 30.0
MOUNT_HOLE_COUNT = 4

base = s3d.cylinder("ValveCover", OUTER_DIAMETER, COVER_THICKNESS)
rim = s3d.at(s3d.cylinder("Rim", OUTER_DIAMETER + 2 * RIM_THICKNESS, RIM_HEIGHT), z=COVER_THICKNESS)
s3d.join(base, rim)
s3d.fillet(base, FILLET_RADIUS, edges="top")
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
slots = s3d.extrude("VentSlot", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), COVER_THICKNESS + RIM_HEIGHT + 1)
slots = s3d.at(slots, on=[s3d.Frame((0, 0, 0)), s3d.Frame((VENT_SPACING, 0, 0)), s3d.Frame((-VENT_SPACING, 0, 0))])
s3d.cut(base, slots)