import sand3d as s3d

DISK_RADIUS = 40
DISK_THICKNESS = 8
TAB_WIDTH = 15
TAB_HEIGHT = 10
GROOVE_WIDTH = 8
GROOVE_DEPTH = 3
FILLET_RADIUS = 2
TAP_DIAMETER = 5
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_DISTANCE = 30
RIB_WIDTH = 5
RIB_HEIGHT = 4

body = s3d.cylinder("main_body", 2 * DISK_RADIUS, DISK_THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, DISK_THICKNESS), y=DISK_RADIUS - TAB_HEIGHT / 2)
s3d.join(body, tab)
outer_groove_radius = DISK_RADIUS - GROOVE_WIDTH / 2
inner_groove_radius = outer_groove_radius - GROOVE_WIDTH
groove = s3d.tube("annular_groove_tool", 2 * outer_groove_radius, 2 * inner_groove_radius, GROOVE_DEPTH)
s3d.at(groove, z=DISK_THICKNESS - GROOVE_DEPTH)
s3d.cut(body, groove)
s3d.hole(body, TAP_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_DISTANCE))
ribs = s3d.at(s3d.box("relief_tool", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), z=0)
s3d.cut(body, s3d.at(ribs, on=s3d.ring(4, DISK_RADIUS - RIB_WIDTH / 2)))
s3d.chamfer(body, FILLET_RADIUS, edges="side")