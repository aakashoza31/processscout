import sand3d as s3d

WIDTH = 406.4
LENGTH = 558.8
SLAB_HEIGHT = 76.2
TRAY_WIDTH = 393.7
TRAY_Y_MIN = -106.63
TRAY_Y_MAX = 268.02
TRAY_DEPTH = 19.05
REAR_POCKET_Y_MIN = -278.08
REAR_POCKET_Y_MAX = -132.03
REAR_POCKET_DEPTH = 25.4
DIVIDER_WIDTH = 6.35
DIVIDER_HEIGHT = 6.35
DIVIDER_Y_MIN = 38.1

body = s3d.box("Formed tray", WIDTH, LENGTH, SLAB_HEIGHT)
tray_y_center = (TRAY_Y_MIN + TRAY_Y_MAX) / 2
tray = s3d.at(s3d.box("tray tool", TRAY_WIDTH, TRAY_Y_MAX - TRAY_Y_MIN, TRAY_DEPTH), y=tray_y_center, z=SLAB_HEIGHT - TRAY_DEPTH)
s3d.cut(body, tray)
rear_y_center = (REAR_POCKET_Y_MIN + REAR_POCKET_Y_MAX) / 2
rear = s3d.at(s3d.box("rear tool", TRAY_WIDTH, REAR_POCKET_Y_MAX - REAR_POCKET_Y_MIN, REAR_POCKET_DEPTH), y=rear_y_center, z=SLAB_HEIGHT - REAR_POCKET_DEPTH)
s3d.cut(body, rear)
rib_y_center = (DIVIDER_Y_MIN + TRAY_Y_MAX) / 2
rib = s3d.at(s3d.box("Tray divider", DIVIDER_WIDTH, TRAY_Y_MAX - DIVIDER_Y_MIN, DIVIDER_HEIGHT), y=rib_y_center, z=SLAB_HEIGHT - TRAY_DEPTH)
s3d.join(body, rib)
s3d.fillet(body, 38.1, edges="side")