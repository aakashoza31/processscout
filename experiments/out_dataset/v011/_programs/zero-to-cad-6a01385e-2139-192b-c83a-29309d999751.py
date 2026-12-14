import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 8.0
TAB_WIDTH = 20.0
TAB_LENGTH = 30.0
TAB_HEIGHT = 6.0
FILLET_RADIUS = 1.0
THREAD_DIAMETER = 4.0
THREAD_DEPTH = 4.0
HEX_FLAT_DISTANCE = 5.0
HEX_DEPTH = 3.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_LENGTH), TAB_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, tab)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.pocket(base, s3d.polygon(6, HEX_FLAT_DISTANCE), depth=HEX_DEPTH, on=base.face("top"))
s3d.hole(base, THREAD_DIAMETER, depth=THREAD_DEPTH, on=base.face("bottom"))