import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 25.0
BLOCK_HEIGHT = 50.0
RIM_CHAMFER = 2.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 5.0
RIB_POSITION = 20.0
CLEARANCE_HOLE_DIA = 12.0
MOUNT_TAB_WIDTH = 12.0
MOUNT_TAB_HEIGHT = 6.0
MOUNT_TAB_DEPTH = 8.0
MOUNT_TAB_COUNT = 2

body = s3d.cylinder("Body", OUTER_RADIUS * 2, BLOCK_HEIGHT)
s3d.chamfer(body, RIM_CHAMFER, edges="top")
s3d.hole(body, CLEARANCE_HOLE_DIA)
rib = s3d.at(s3d.cylinder("Inner rib", (INNER_RADIUS - RIB_THICKNESS) * 2, RIB_WIDTH), z=RIB_POSITION)
s3d.join(body, rib)
notch = s3d.at(s3d.box("Mounting notch", MOUNT_TAB_WIDTH, MOUNT_TAB_DEPTH, BLOCK_HEIGHT - MOUNT_TAB_HEIGHT), z=MOUNT_TAB_HEIGHT)
notches = s3d.at(notch, on=s3d.ring(MOUNT_TAB_COUNT, OUTER_RADIUS - MOUNT_TAB_DEPTH / 2))
s3d.cut(body, notches)