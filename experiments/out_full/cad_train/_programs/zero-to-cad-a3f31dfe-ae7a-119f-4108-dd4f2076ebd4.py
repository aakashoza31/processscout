import sand3d as s3d

ARM_LENGTH = 80.0
PROFILE_WIDTH = 15.0
PROFILE_HEIGHT = 8.0
MID_OFFSET = 20.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 5.0
COUNTERBORE_CSK_DIAMETER = 3.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
TAB_WIDTH = 6.0
TAB_HEIGHT = 12.0
TAB_THICKNESS = 4.0
BOOLEAN_EXTRA_DEPTH = PROFILE_HEIGHT + TAB_THICKNESS

arm = s3d.sweep("Arm", s3d.rect(PROFILE_WIDTH, PROFILE_HEIGHT), s3d.spline([(0, 0, 0), (ARM_LENGTH / 2, 0, MID_OFFSET), (ARM_LENGTH, 0, 0)], tangents=((1, 0, 4 * MID_OFFSET / ARM_LENGTH), (1, 0, -4 * MID_OFFSET / ARM_LENGTH))))
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=ARM_LENGTH, y=PROFILE_HEIGHT / 2 + TAB_THICKNESS / 2)
s3d.join(arm, tab)
start_hole = s3d.at(s3d.cylinder("Countersink", COUNTERBORE_CSK_DIAMETER, BOOLEAN_EXTRA_DEPTH), x=BOOLEAN_EXTRA_DEPTH / 2, ry=90)
s3d.cut(arm, start_hole)
counterbore = s3d.at(s3d.cone("Counterbore", COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH, d2=COUNTERBORE_CSK_DIAMETER), x=COUNTERBORE_DEPTH / 2, ry=90)
s3d.cut(arm, counterbore)
mount_holes = s3d.at(s3d.cylinder("Mount holes", MOUNT_HOLE_DIAMETER, BOOLEAN_EXTRA_DEPTH), on=[s3d.Frame((ARM_LENGTH * 0.3, 0, 4 * MID_OFFSET * 0.3 * (1 - 0.3)), normal=(0, 1, 0)), s3d.Frame((ARM_LENGTH * 0.6, 0, 4 * MID_OFFSET * 0.6 * (1 - 0.6)), normal=(0, 1, 0))])
s3d.cut(arm, mount_holes)