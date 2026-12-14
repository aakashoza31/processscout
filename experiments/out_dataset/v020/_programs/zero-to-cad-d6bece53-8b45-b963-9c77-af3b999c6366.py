import sand3d as s3d

LEAF_WIDTH = 60.0
LEAF_HEIGHT = 30.0
LEAF_THICKNESS = 5.0
NOTCH_WIDTH = 8.0
NOTCH_HEIGHT = 4.0
HINGE_PIN_DIAMETER = 6.0
HINGE_CLEARANCE = 0.2
PILOT_HOLE_DIA = 3.0
PILOT_OFFSET_FROM_TOP = 10.0
DOGBONE_WIDTH = 12.0
DOGBONE_HEIGHT = 18.0
DOGBONE_RADIUS = 2.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 1.0
RIB_LENGTH = 12.0
RIB_SPACING = 6.0

plate = s3d.extrude("Leaf", s3d.rect(LEAF_WIDTH, LEAF_HEIGHT), LEAF_THICKNESS)
notch = s3d.extrude("Notch", s3d.rect(NOTCH_WIDTH, NOTCH_HEIGHT), LEAF_THICKNESS)
plate = s3d.cut(plate, s3d.at(notch, z=0))
s3d.hole(plate, HINGE_PIN_DIAMETER + HINGE_CLEARANCE, on=(0, -LEAF_HEIGHT / 2 + NOTCH_HEIGHT / 2 + HINGE_PIN_DIAMETER / 2))
s3d.hole(plate, PILOT_HOLE_DIA, on=(0, LEAF_HEIGHT / 2 - PILOT_OFFSET_FROM_TOP))
rib_count = int((LEAF_HEIGHT - 2 * RIB_SPACING) // (RIB_LENGTH + RIB_SPACING))
ribs = []
for i in range(rib_count):
    y = -LEAF_HEIGHT / 2 + RIB_SPACING + (i + 0.5) * (RIB_LENGTH + RIB_SPACING)
    rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_THICKNESS)
    ribs.append(s3d.at(rib, y=y, z=LEAF_THICKNESS - RIB_THICKNESS))
s3d.join(plate, ribs)