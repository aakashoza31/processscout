import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
SPACER_THICKNESS = 15.0
GROOVE_DEPTH = 5.0
CLEARANCE_HOLE_DIAMETER = 10.0
TAP_HOLE_DIAMETER = 8.0
CHAMFER_SIZE = 0.8
INNER_FILLET_RADIUS = 1.5
TAB_WIDTH = 12.0
TAB_THICKNESS = 5.0
TAB_HEIGHT = 6.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
groove_outer_radius = outer_radius - GROOVE_DEPTH
base = s3d.revolve("spacer", [(outer_radius, 0), (outer_radius, SPACER_THICKNESS), (inner_radius, SPACER_THICKNESS), (inner_radius, GROOVE_DEPTH), (groove_outer_radius, GROOVE_DEPTH), (groove_outer_radius, 0)])
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=outer_radius, z=SPACER_THICKNESS)
s3d.join(base, tab)
s3d.transform(base, x=-3)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)