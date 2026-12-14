import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 3.0
CORNER_RADIUS = 2.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 12.0
HOLE_ROW_OFFSET_Y = -15.0
MOUNT_TAB_WIDTH = 20.0
MOUNT_TAB_HEIGHT = 10.0
MOUNT_TAB_THICKNESS = 2.5
RIB_WIDTH = 5.0
RIB_EXTENSION = 20.0
CONNECTOR_CUTOUT_WIDTH = 30.0
CONNECTOR_CUTOUT_HEIGHT = 12.0
EDGE_CHAMFER = 0.5

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=CORNER_RADIUS), PANEL_THICKNESS)
connector = s3d.at(s3d.box("connector cutter", CONNECTOR_CUTOUT_WIDTH, CONNECTOR_CUTOUT_HEIGHT, 2 * PANEL_THICKNESS), y=PANEL_HEIGHT / 2 - CONNECTOR_CUTOUT_HEIGHT / 2, z=PANEL_THICKNESS / 2)
s3d.cut(panel, connector)
tab_center_x = PANEL_WIDTH / 2 + MOUNT_TAB_WIDTH / 2
tabs = s3d.at(s3d.box("mount tabs", MOUNT_TAB_WIDTH, MOUNT_TAB_HEIGHT, MOUNT_TAB_THICKNESS), x=-tab_center_x)
tab_right = s3d.at(s3d.box("mount tab", MOUNT_TAB_WIDTH, MOUNT_TAB_HEIGHT, MOUNT_TAB_THICKNESS), x=tab_center_x)
s3d.join(panel, tabs, tab_right)
s3d.hole(panel, HOLE_DIAMETER, on=[(-tab_center_x, 0, 0), (tab_center_x, 0, 0)])