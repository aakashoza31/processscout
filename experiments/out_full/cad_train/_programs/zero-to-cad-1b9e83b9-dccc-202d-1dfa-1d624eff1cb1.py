import sand3d as s3d
SLEEVE_LENGTH = 70.0
OUTER_DIAMETER = 30.0
WALL_THICKNESS = 4.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 2.0
CHAMFER_SIZE = 1.5
HOLE_COUNT = 2
HOLE_OFFSET = 20.0
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 3.0
TAB_WIDTH = 15.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 4.0
TAB_ANGLE_DEG = 30.0
inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
outer_radius = OUTER_DIAMETER / 2
inner_radius = inner_diameter / 2
groove_radius = inner_radius - GROOVE_DEPTH
sleeve = s3d.revolve("Sleeve", [(outer_radius - CHAMFER_SIZE, 0), (outer_radius, CHAMFER_SIZE), (outer_radius, SLEEVE_LENGTH), (groove_radius, SLEEVE_LENGTH), (groove_radius, SLEEVE_LENGTH - GROOVE_WIDTH), (inner_radius, SLEEVE_LENGTH - GROOVE_WIDTH), (inner_radius, CHAMFER_SIZE), (inner_radius + CHAMFER_SIZE, 0)])
tab = s3d.box("MountingTab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
tab = s3d.at(tab, rz=TAB_ANGLE_DEG, x=OUTER_DIAMETER / 2 + TAB_THICKNESS / 2, z=SLEEVE_LENGTH)
s3d.join(sleeve, tab)
