import sand3d as s3d

CHUTE_OUTER_WIDTH = 30.0
CHUTE_NOTCH_DEPTH = 5.0
FILLET_RADIUS = 1.5
VENT_WIDTH = 18.0
VENT_HEIGHT = 12.0
VENT_DEPTH = 4.0
BASE_DIAMETER = 60.0
BASE_LENGTH = 80.0

base = s3d.cylinder("Chute", BASE_DIAMETER, BASE_LENGTH)
base = s3d.at(base, x=-BASE_LENGTH / 2, y=0, z=BASE_DIAMETER / 2, ry=90)
notch = s3d.cylinder("notch", CHUTE_OUTER_WIDTH, CHUTE_NOTCH_DEPTH)
notch_a = s3d.at(s3d.copy(notch), x=-BASE_LENGTH / 2, z=BASE_DIAMETER / 2 - CHUTE_OUTER_WIDTH / 2)
notch_b = s3d.at(notch, x=-BASE_LENGTH / 2, z=BASE_DIAMETER / 2 + CHUTE_OUTER_WIDTH / 2 - CHUTE_NOTCH_DEPTH)
s3d.cut(base, notch_a, notch_b)
vent = s3d.box("vent tool", VENT_WIDTH, VENT_HEIGHT, VENT_DEPTH)
vent = s3d.at(vent, x=0, z=BASE_DIAMETER - VENT_DEPTH)
s3d.cut(base, vent)
s3d.fillet(base, FILLET_RADIUS)