import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
CAP_HEIGHT = 12.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
VENT_COUNT = 8
VENT_WIDTH = 4.0
VENT_LENGTH = 12.0
VENT_DEPTH = 2.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 6.0
body = s3d.extrude("cap", s3d.circle(OUTER_DIAMETER), CAP_HEIGHT)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, CAP_HEIGHT), x=OUTER_DIAMETER / 2 - TAB_WIDTH / 2)
s3d.join(body, tab)
s3d.hole(body, INNER_DIAMETER)
rib = s3d.extrude("rib", s3d.circle(OUTER_DIAMETER), RIB_HEIGHT, on=s3d.Frame((0, 0, CAP_HEIGHT - RIB_HEIGHT)))
s3d.hole(rib, OUTER_DIAMETER - 2 * RIB_THICKNESS)
s3d.join(body, rib)
vents = s3d.extrude("vent", s3d.rect(VENT_WIDTH, VENT_LENGTH), VENT_DEPTH)
s3d.cut(body, s3d.at(vents, on=s3d.ring(VENT_COUNT, OUTER_DIAMETER / 2 - RIB_THICKNESS - VENT_WIDTH / 2).move(z=CAP_HEIGHT - VENT_DEPTH)))