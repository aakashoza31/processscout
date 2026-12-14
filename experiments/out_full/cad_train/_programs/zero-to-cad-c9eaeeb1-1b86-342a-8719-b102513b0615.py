import sand3d as s3d

TOTAL_WIDTH = 80.0
TOTAL_HEIGHT = 60.0
WALL_THICKNESS = 5.0
EXTRUDE_LENGTH = 30.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 8.0
TAB_SPACING = 12.0
INNER_FILLET_RADIUS = 3.0
OUTER_CHAMFER = 2.0
CENTRAL_BORE_DIAMETER = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 20.0

inner_width = TOTAL_WIDTH - 2 * WALL_THICKNESS
inner_height = TOTAL_HEIGHT - 2 * WALL_THICKNESS
inner_depth = EXTRUDE_LENGTH - WALL_THICKNESS
cutter_extra_depth = WALL_THICKNESS
hole_depth = EXTRUDE_LENGTH + 2 * cutter_extra_depth
base = s3d.box("Base", TOTAL_WIDTH, TOTAL_HEIGHT, EXTRUDE_LENGTH)
cavity = s3d.at(s3d.box("Cavity", inner_width, inner_height, inner_depth + cutter_extra_depth), z=-cutter_extra_depth)
s3d.cut(base, cavity)
tab_count = int((TOTAL_HEIGHT - TAB_HEIGHT) // (TAB_HEIGHT + TAB_SPACING))
tabs = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, EXTRUDE_LENGTH), x=TOTAL_WIDTH / 2 + TAB_WIDTH / 2, y=-TOTAL_HEIGHT / 2 + TAB_SPACING / 2 + TAB_HEIGHT / 2, z=0)
for index in range(1, tab_count):
    tab = s3d.at(s3d.copy(tabs), y=-TOTAL_HEIGHT / 2 + TAB_SPACING / 2 + TAB_HEIGHT / 2 + index * (TAB_HEIGHT + TAB_SPACING))
    s3d.join(base, tab)
s3d.join(base, tabs)
s3d.hole(base, CENTRAL_BORE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y))
s3d.chamfer(base, OUTER_CHAMFER, angle=45)
