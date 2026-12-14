import sand3d as s3d

OUTER_DIAMETER = 80
THICKNESS = 5
CENTRAL_HOLE_DIAMETER = 20
RIB_WIDTH = 10
RIB_HEIGHT = 3
BEARING_HOLE_DIAMETER = 6
BEARING_CIRCLE_RADIUS = 30
BEARING_HOLE_COUNT = 8
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 12
TAB_HEIGHT = 8
TAB_OFFSET = 5
SLOT_WIDTH = 4
SLOT_HEIGHT = 2

DISTANCE = OUTER_DIAMETER / 2 - TAB_WIDTH / 2 - TAB_OFFSET

base = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top bottom", angle=45)
rib = s3d.extrude("rib", s3d.circle(OUTER_DIAMETER), RIB_HEIGHT, z=THICKNESS) if False else s3d.at(s3d.extrude("rib", s3d.circle(OUTER_DIAMETER), RIB_HEIGHT), z=THICKNESS)
rib_inner = s3d.at(s3d.extrude("rib inner", s3d.circle(OUTER_DIAMETER - 2 * RIB_WIDTH), RIB_HEIGHT + 2), z=THICKNESS - 1)
s3d.cut(rib, rib_inner)
s3d.join(base, rib)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.hole(base, BEARING_HOLE_DIAMETER, on=s3d.ring(BEARING_HOLE_COUNT, BEARING_CIRCLE_RADIUS))
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS, on=s3d.Frame((DISTANCE, 0, THICKNESS + RIB_HEIGHT)))

def tab(x):
    piece = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), x=x)
    s3d.join(base, piece)

tab(DISTANCE)
tab(-DISTANCE)