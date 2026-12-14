import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
LID_HEIGHT = 10.0
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 6.0
TAB_LENGTH = 8.0
TAB_THICKNESS = 1.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
shell = s3d.revolve("Shell", [(outer_radius, 0), (outer_radius, LID_HEIGHT - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, LID_HEIGHT), (inner_radius + CHAMFER_DISTANCE, LID_HEIGHT), (inner_radius, LID_HEIGHT - CHAMFER_DISTANCE), (inner_radius, 0)])
tab = s3d.at(s3d.box("Tab", TAB_THICKNESS, TAB_WIDTH, TAB_LENGTH), x=outer_radius, z=LID_HEIGHT / 2 - TAB_WIDTH / 2 + TAB_LENGTH / 2 - TAB_LENGTH / 2)
s3d.join(shell, tab)