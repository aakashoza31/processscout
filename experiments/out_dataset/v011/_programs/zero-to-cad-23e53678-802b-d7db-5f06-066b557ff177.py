import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_BORE_DIAMETER = 20.0
RETAINER_THICKNESS = 10.0
PIN_DIAMETER = 8.0
PIN_LENGTH = 12.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_OFFSET = 4.0
RIB_COUNT = 6
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_CUT_DEPTH = 3.0

retainer = s3d.tube("retainer", OUTER_DIAMETER, INNER_BORE_DIAMETER, RETAINER_THICKNESS)
s3d.hole(retainer, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
pocket_tool = s3d.extrude("rib pocket", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_CUT_DEPTH)
pocket_tool = s3d.at(pocket_tool, z=RETAINER_THICKNESS - RIB_CUT_DEPTH)
s3d.cut(retainer, s3d.at(pocket_tool, on=s3d.ring(RIB_COUNT, (INNER_BORE_DIAMETER + OUTER_DIAMETER) / 4)))
pin = s3d.extrude("pin", s3d.circle(PIN_DIAMETER), PIN_LENGTH, both=True)
pin = s3d.at(pin, x=OUTER_DIAMETER / 2 + PIN_LENGTH / 2, z=0, ry=90)
s3d.fillet(pin, FILLET_RADIUS)
s3d.join(retainer, pin)