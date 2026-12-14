import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
LENGTH = 40.0
WALL_THICKNESS = (OUTER_DIAMETER - INNER_DIAMETER) / 2.0
RIB_WIDTH = 4.0
RIB_EXTRA = 2.0
RIB_HEIGHT = WALL_THICKNESS + 2 * RIB_EXTRA
RIB_COUNT = 12
KEYSLOT_WIDTH = 6.0
KEYSLOT_DEPTH = WALL_THICKNESS / 2.0

housing = s3d.tube("housing", OUTER_DIAMETER, INNER_DIAMETER, LENGTH)
housing = s3d.at(housing, z=LENGTH)
ribs = s3d.extrude("ribs", s3d.rect(RIB_WIDTH, RIB_HEIGHT), 2 * LENGTH, both=True)
ribs = s3d.at(ribs, on=s3d.ring(RIB_COUNT, INNER_DIAMETER / 2.0 + WALL_THICKNESS / 2.0), z=LENGTH)
s3d.join(housing, ribs)
keyslot = s3d.box("keyslot", KEYSLOT_WIDTH, KEYSLOT_DEPTH, 2 * LENGTH)
keyslot = s3d.at(keyslot, x=INNER_DIAMETER / 2.0 + KEYSLOT_DEPTH / 2.0, z=LENGTH)
s3d.cut(housing, keyslot)