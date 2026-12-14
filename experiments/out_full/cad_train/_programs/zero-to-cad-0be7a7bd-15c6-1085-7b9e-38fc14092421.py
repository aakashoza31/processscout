import sand3d as s3d

TOTAL_LENGTH = 80.0
TOTAL_WIDTH = 40.0
PLATE_THICKNESS = 5.0
WEB_WIDTH = 15.0
WEB_HEIGHT = 8.0
TAB_WIDTH = 8.0
TAB_EXTENSION = 20.0
TAB_CHAMFER = 1.0
BEARING_HOLE_DIAMETER = 12.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 12.0
MOUNT_HOLE_OFFSET = 6.0

base = s3d.box("base", TOTAL_LENGTH, TOTAL_WIDTH, PLATE_THICKNESS)
web = s3d.at(s3d.box("web", WEB_WIDTH, TOTAL_WIDTH, WEB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, web)

def tab(center_x):
    bottom = s3d.at(s3d.rect(TAB_WIDTH, TAB_EXTENSION), x=center_x, z=PLATE_THICKNESS)
    top_profile = s3d.rect(TAB_WIDTH - 2 * TAB_CHAMFER, TAB_EXTENSION)
    top = s3d.at(top_profile, x=center_x, z=2 * PLATE_THICKNESS)
    return s3d.loft("tab", bottom, top)

left_tab_x = -TOTAL_LENGTH / 2 + TAB_WIDTH / 2
right_tab_x = TOTAL_LENGTH / 2 - TAB_WIDTH / 2
s3d.join(base, tab(left_tab_x), tab(right_tab_x))
s3d.hole(base, BEARING_HOLE_DIAMETER, depth=PLATE_THICKNESS + WEB_HEIGHT, on=s3d.Frame((0, 0, PLATE_THICKNESS + WEB_HEIGHT)))
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=PLATE_THICKNESS, on=[s3d.Frame((left_tab_x, MOUNT_HOLE_OFFSET, 2 * PLATE_THICKNESS)), s3d.Frame((left_tab_x, -MOUNT_HOLE_OFFSET, 2 * PLATE_THICKNESS)), s3d.Frame((right_tab_x, MOUNT_HOLE_OFFSET, 2 * PLATE_THICKNESS)), s3d.Frame((right_tab_x, -MOUNT_HOLE_OFFSET, 2 * PLATE_THICKNESS))])