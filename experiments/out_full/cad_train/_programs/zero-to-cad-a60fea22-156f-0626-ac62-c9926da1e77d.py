import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
HEIGHT = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_COUNT = 6
THROUGH_HOLE_DIAMETER = 6.0
TAB_WIDTH = 12.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 5.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
RIB_RADIUS = (INNER_RADIUS + OUTER_RADIUS) / 2.0

base = s3d.extrude("guard", s3d.circle(OUTER_RADIUS * 2), HEIGHT)
s3d.hole(base, INNER_RADIUS * 2)
s3d.fillet(base, FILLET_RADIUS, edges="top")
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, RIB_RADIUS), z=HEIGHT)
s3d.join(base, ribs)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=OUTER_RADIUS, z=0)
s3d.join(base, tab)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")