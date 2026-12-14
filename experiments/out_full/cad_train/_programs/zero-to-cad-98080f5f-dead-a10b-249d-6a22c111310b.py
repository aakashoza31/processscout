import sand3d as s3d

CAP_OUTER_DIAMETER = 60.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
TOP_THICKNESS = 3.0
BOTTOM_FILLET = 0.5
GROOVE_WIDTH = 2.5
GROOVE_DEPTH = 2.0
BOLT_HOLE_DIAMETER = 4.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 3.0
RIB_COUNT = 4
TAB_WIDTH = 8.0
TAB_HEIGHT = 4.0
TAB_THICKNESS = WALL_THICKNESS

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
groove_outer_radius = inner_radius - GROOVE_WIDTH
interior_height = CAP_HEIGHT - TOP_THICKNESS
tab_center_x = outer_radius - WALL_THICKNESS / 2
rib_center_x = outer_radius - WALL_THICKNESS / 2 - RIB_WIDTH / 2

body = s3d.cylinder("Cap", CAP_OUTER_DIAMETER, CAP_HEIGHT)
s3d.pocket(body, s3d.circle(inner_radius * 2), depth=interior_height, on=body.face("top"))
groove = s3d.tube("Bottom groove", inner_radius * 2, groove_outer_radius * 2, GROOVE_DEPTH)
s3d.cut(body, groove)
s3d.hole(body, BOLT_HOLE_DIAMETER)

tab = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=tab_center_x, z=CAP_HEIGHT - TAB_HEIGHT)
s3d.join(body, tab)

ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, interior_height), on=s3d.ring(RIB_COUNT, rib_center_x))
s3d.join(body, ribs)