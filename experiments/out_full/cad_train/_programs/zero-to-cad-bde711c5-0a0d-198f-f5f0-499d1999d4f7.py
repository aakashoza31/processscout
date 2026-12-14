import sand3d as s3d
OUTER_DIA = 60.0
INNER_DIA = 30.0
MAIN_LEN = 70.0
FLANGE_DIA = 80.0
FLANGE_THK = 10.0
CAVITY_DIA = 30.0
CAVITY_DEPTH = 15.0
CHAMFER_SIZE = 1.5
RIB_WIDTH = 5.0
RIB_THK = 2.0
RIB_SPACING = 12.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_OFFSET = 20.0

body = s3d.cylinder("parametric_flanged_body", OUTER_DIA, MAIN_LEN)
s3d.hole(body, INNER_DIA)
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIA, FLANGE_THK - CHAMFER_SIZE), z=MAIN_LEN)
bevel = s3d.at(s3d.cone("flange_bevel", FLANGE_DIA, CHAMFER_SIZE, d2=FLANGE_DIA - 2 * CHAMFER_SIZE), z=MAIN_LEN + FLANGE_THK - CHAMFER_SIZE)
s3d.join(body, flange, bevel)
s3d.hole(body, CAVITY_DIA, on=s3d.Frame((0, 0, MAIN_LEN + FLANGE_THK)))
s3d.hole(body, MOUNT_HOLE_DIA, depth=FLANGE_THK + 1.0, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET).move(z=MAIN_LEN + FLANGE_THK))