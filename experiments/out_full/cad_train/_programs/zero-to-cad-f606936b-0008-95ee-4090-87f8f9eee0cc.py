import sand3d as s3d

OUTER_DIA = 80.0
HOLE_DIA = 20.0
COLLAR_WIDTH = 10.0
COLLAR_HEIGHT = 6.0
BASE_THICKNESS = 4.0
OUTER_CHAMFER = 2.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 30.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
RIB_SPACING = 15.0

base = s3d.cylinder("base", OUTER_DIA, BASE_THICKNESS)
s3d.hole(base, HOLE_DIA)
notch = s3d.at(s3d.box("notch", OUTER_DIA * 0.6, OUTER_DIA * 0.1, BASE_THICKNESS), z=-BASE_THICKNESS / 2)
s3d.cut(base, notch)
collar = s3d.at(s3d.tube("collar", HOLE_DIA + 2 * COLLAR_WIDTH, HOLE_DIA, COLLAR_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, collar)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
pockets = s3d.at(s3d.box("underside_pocket", RIB_WIDTH, RIB_WIDTH, RIB_THICKNESS + BASE_THICKNESS / 2), on=s3d.grid(5, 5, RIB_SPACING, RIB_SPACING), z=-BASE_THICKNESS / 2)
s3d.cut(base, pockets)
