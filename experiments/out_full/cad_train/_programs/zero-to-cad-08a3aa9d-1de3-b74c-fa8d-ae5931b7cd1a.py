import sand3d as s3d

OUTER_DIA = 80.0
HUB_DIA = 30.0
GROOVE_DIA = 70.0
RIM_THICKNESS = 10.0
HUB_THICKNESS = 15.0
TOTAL_HEIGHT = RIM_THICKNESS + HUB_THICKNESS
GROOVE_WIDTH = 3.0
KEYWAY_WIDTH = 5.0
KEYWAY_DEPTH = 3.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 5.0
RIB_COUNT = 4
FILLET_SIZE = 1.0

body = s3d.cylinder("Wheel", OUTER_DIA, TOTAL_HEIGHT)
s3d.fillet(body, FILLET_SIZE, edges="all")
# The bottom recess leaves an annular rim for the lower ten millimetres.
s3d.cut(body, s3d.at(s3d.cylinder("Groove cutter", GROOVE_DIA, RIM_THICKNESS), z=0))
s3d.hole(body, HUB_DIA)
keyway = s3d.at(s3d.box("Keyway", KEYWAY_WIDTH, HUB_THICKNESS, KEYWAY_DEPTH), x=HUB_DIA / 2, y=0, z=TOTAL_HEIGHT - HUB_THICKNESS / 2 - KEYWAY_DEPTH / 2)
s3d.cut(body, keyway)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, HUB_THICKNESS), on=s3d.ring(RIB_COUNT, HUB_DIA / 2 + RIB_WIDTH / 2), z=0)
s3d.join(body, ribs)