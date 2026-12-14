import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
HEIGHT = 30
GROOVE_DEPTH = 2
GROOVE_WIDTH = 4
TAB_WIDTH = 8
TAB_THICKNESS = 3
TAB_HEIGHT = 6
NUM_TABS = 8
CHAMFER_DIST = 1

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
mid_radius = outer_radius - WALL_THICKNESS / 2
ring = s3d.revolve("Ring", [(inner_radius, 0), (outer_radius - GROOVE_DEPTH, 0), (outer_radius - GROOVE_DEPTH, GROOVE_WIDTH), (outer_radius, GROOVE_WIDTH), (outer_radius, HEIGHT - CHAMFER_DIST), (outer_radius - CHAMFER_DIST, HEIGHT), (inner_radius + CHAMFER_DIST, HEIGHT), (inner_radius, HEIGHT - CHAMFER_DIST)])
tab = s3d.box("Tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT)
tabs = s3d.at(tab, z=HEIGHT / 2, on=s3d.ring(NUM_TABS, mid_radius))
s3d.join(ring, tabs)