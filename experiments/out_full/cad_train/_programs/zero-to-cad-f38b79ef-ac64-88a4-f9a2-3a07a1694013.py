import sand3d as s3d

OUTER_DIAMETER = 80
THICKNESS = 10
WALL_THICKNESS = 2
CENTRAL_HOLE_DIAMETER = 10
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 5
TAB_LENGTH = 15
TAB_HEIGHT = 5
NUMBER_OF_TABS = 4

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
ring = s3d.revolve("Ring", [(outer_radius - CHAMFER_DISTANCE, 0), (inner_radius + CHAMFER_DISTANCE, 0), (inner_radius, CHAMFER_DISTANCE), (inner_radius, THICKNESS - CHAMFER_DISTANCE), (inner_radius + CHAMFER_DISTANCE, THICKNESS), (outer_radius - CHAMFER_DISTANCE, THICKNESS), (outer_radius, THICKNESS - CHAMFER_DISTANCE), (outer_radius, CHAMFER_DISTANCE)])
tabs = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_LENGTH, TAB_HEIGHT), on=s3d.ring(NUMBER_OF_TABS, outer_radius - TAB_WIDTH / 2), z=THICKNESS)
s3d.join(ring, tabs)