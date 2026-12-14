import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
HEIGHT = 20.0
RIB_THICKNESS = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_COUNT = 12
RIB_LENGTH = 20.0
CHAMFER_DISTANCE = 2.0
DRILL_DIAMETER = 12.0
DRILL_DEPTH = 15.0

base = s3d.cylinder("base", OUTER_DIAMETER, HEIGHT)
s3d.hole(base, DRILL_DIAMETER, depth=DRILL_DEPTH, on=base.face("top"))
rib_profile = s3d.rect(RIB_LENGTH, RIB_WIDTH, chamfer=CHAMFER_DISTANCE)
rib = s3d.extrude("rib", rib_profile, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, INNER_DIAMETER / 2 + RIB_LENGTH / 2), z=HEIGHT)
s3d.join(base, ribs)