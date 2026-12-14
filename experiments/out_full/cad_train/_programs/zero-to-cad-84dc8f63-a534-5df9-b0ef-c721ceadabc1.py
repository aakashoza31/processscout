import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 8.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_HOLE_DIAMETER = 5.0
TAB_COUNT = 4
RIB_THICKNESS = 1.5
RIB_WIDTH = 5.0
RIB_LENGTH = INNER_DIAMETER / 2 - 5.0
RIB_COUNT = 6
KNURL_PITCH = 8.0
KNURL_HEIGHT = 1.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
tab_radius = outer_radius + TAB_HEIGHT / 2
rib_radius = inner_radius * 0.8

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
s3d.pocket(plate, s3d.circle(OUTER_DIAMETER - 2 * GROOVE_WIDTH), depth=GROOVE_DEPTH, on=plate.face("top"))
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, PLATE_THICKNESS), on=s3d.ring(TAB_COUNT, tab_radius))
s3d.join(plate, tabs)
s3d.hole(plate, TAB_HOLE_DIAMETER, on=s3d.ring(TAB_COUNT, tab_radius))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius))
s3d.join(plate, ribs)