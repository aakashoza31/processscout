import sand3d as s3d

BODY_LENGTH = 80.0
BODY_WIDTH = 30.0
BODY_HEIGHT = 20.0
KEY_SLOT_WIDTH = 8.0
KEY_SLOT_HEIGHT = 12.0
KEY_SLOT_DEPTH = 30.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
FILLET_RADIUS = 2.0

body = s3d.box("Body", BODY_WIDTH, BODY_HEIGHT, BODY_LENGTH)
slot = s3d.at(s3d.box("Key slot", KEY_SLOT_DEPTH + BODY_WIDTH / 10, KEY_SLOT_WIDTH, KEY_SLOT_HEIGHT), z=BODY_LENGTH / 2)
s3d.cut(body, slot)
rib_offset = BODY_WIDTH / 2 - RIB_THICKNESS / 2
rib_z_positive = BODY_LENGTH / 2 + rib_offset
rib_z_negative = BODY_LENGTH / 2 - rib_offset
rib_y_positive = BODY_HEIGHT / 2 + RIB_THICKNESS / 2
rib_y_negative = -BODY_HEIGHT / 2 - RIB_THICKNESS / 2
rib_a = s3d.box("Positive side rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
s3d.fillet(rib_a, FILLET_RADIUS, edges="all")
rib_a = s3d.at(rib_a, y=rib_y_positive, z=rib_z_positive)
rib_b = s3d.box("Negative side rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
s3d.fillet(rib_b, FILLET_RADIUS, edges="all")
rib_b = s3d.at(rib_b, y=rib_y_negative, z=rib_z_negative)
s3d.join(body, rib_a, rib_b)