import sand3d as s3d
OVERALL_LENGTH = 70.0
OUTER_DIAMETER = 85.0
WALL_THICKNESS = 5.0
BEARING_DIAMETER = 30.0
BEARING_WIDTH = 12.0
RELIEF_GROOVE_DEPTH = 2.0
RELIEF_GROOVE_WIDTH = 10.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 5.0
TAB_THICKNESS = 4.0
CHAMFER_SIZE = 0.8

outer_radius = OUTER_DIAMETER / 2
bearing_cut_depth = BEARING_WIDTH + WALL_THICKNESS
bearing_cut_start = outer_radius - WALL_THICKNESS / 2

shell = s3d.tube("shell", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, OVERALL_LENGTH)
tab = s3d.box("mounting tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT)
tab = s3d.at(tab, y=outer_radius - TAB_THICKNESS / 2)
tab = s3d.chamfer(tab, CHAMFER_SIZE, edges="all")
shell = s3d.join(shell, tab)
bearing_tool = s3d.cylinder("bearing seat tool", BEARING_DIAMETER, bearing_cut_depth)
bearing_tool = s3d.at(bearing_tool, x=bearing_cut_start, y=0, z=OVERALL_LENGTH / 2, ry=90)
shell = s3d.cut(shell, bearing_tool)