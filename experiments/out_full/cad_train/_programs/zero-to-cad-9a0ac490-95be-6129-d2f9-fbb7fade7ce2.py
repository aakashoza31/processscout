import sand3d as s3d

OUTER_WIDTH = 80
OUTER_HEIGHT = 60
CORNER_RADIUS = 5
WALL_THICKNESS = 2
THICKNESS = 8
SLOT_WIDTH = 30
SLOT_HEIGHT = 10
TAB_WIDTH = 15
TAB_HEIGHT = 10
RIB_WIDTH = 6
RIB_HEIGHT = 4
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_OFFSET_X = 20
MOUNT_HOLE_OFFSET_Y = 20
CHAMFER_SIZE = 1

body = s3d.extrude("Body", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), THICKNESS)
slot = s3d.extrude("Slot", s3d.slot(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS)
body = s3d.cut(body, slot)
cavity_width = OUTER_WIDTH - 2 * WALL_THICKNESS
cavity_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
cavity_radius = CORNER_RADIUS - WALL_THICKNESS
cavity = s3d.at(s3d.extrude("Interior cavity", s3d.rect(cavity_width, cavity_height, r=cavity_radius), THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
body = s3d.cut(body, cavity)
tab_center_x = OUTER_WIDTH / 2 + TAB_WIDTH / 2
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), x=tab_center_x)
body = s3d.join(body, tab)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, OUTER_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT), z=WALL_THICKNESS + RIB_HEIGHT)
body = s3d.join(body, rib)
mounts = s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y)
s3d.hole(body, MOUNT_HOLE_DIA, on=mounts)