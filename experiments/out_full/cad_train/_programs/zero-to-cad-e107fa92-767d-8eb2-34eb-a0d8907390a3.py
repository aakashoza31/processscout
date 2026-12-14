import sand3d as s3d
L = 80.0
W = 60.0
T = 8.0
WALL = 4.0
SENSOR_W = 20.0
SENSOR_H = 10.0
SENSOR_DEPTH = 4.0
SNAP_ARM_LEN = 15.0
SNAP_ARM_WIDTH = 6.0
SNAP_ARM_THICKNESS = 2.0
CHAMFER = 2.0
PENETRATION = 0.6
base = s3d.box("Parametric solid", L, W, T)
s3d.chamfer(base, CHAMFER)
s3d.cut(base, s3d.at(s3d.box("opening", L - 2 * WALL, W - 2 * WALL, T + 2 * CHAMFER), z=-CHAMFER))
snap_offset_z = -(T / 2 - WALL - SNAP_ARM_LEN / 2)
tab_x = L / 2 - SNAP_ARM_THICKNESS / 2 - PENETRATION
notch_len = SNAP_ARM_LEN / 6
notch_depth = SNAP_ARM_THICKNESS / 2
notch_z_min = snap_offset_z + SNAP_ARM_LEN / 2 - notch_len
arm = s3d.at(s3d.box("snap arm", SNAP_ARM_THICKNESS, SNAP_ARM_WIDTH, SNAP_ARM_LEN), x=tab_x + SNAP_ARM_THICKNESS / 2, z=0)
notch = s3d.at(s3d.box("notch", notch_depth, SNAP_ARM_WIDTH, notch_len), x=tab_x + SNAP_ARM_THICKNESS - notch_depth / 2, z=notch_z_min)
s3d.cut(arm, notch)
s3d.join(base, arm)