import sand3d as s3d

BODY_RADIUS = 14.3002
BODY_LENGTH = 40.5892
SIDE_FLAT_X = 13.0937
SIDE_CUT_Y = 22.31
SIDE_CUT_Y_BOTTOM = -21.31
FLANGE_RADIUS = 18.288
FLANGE_THICKNESS = 1.651
SLOT_HALF_WIDTH = 6.35
SLOT_OUTER_Y = 6.858
SLOT_INNER_Y = 1.4605
SLOT_DEPTH = 9.7536
SIDE_CUT_LENGTH = 37.084
SIDE_CUT_CENTER_Z = 1.752 + SIDE_CUT_LENGTH / 2
DETAIL_DEPTH = 9.5631
BASE_Z = DETAIL_DEPTH
# Measured x corner coordinates of the two raised end-face details.
DETAIL_X_RANGES = [(-4.9657, -4.1783), (5.1435, 5.9563)]
DETAIL_Y_BOTTOM = -4.191
DETAIL_Y_TOP = 3.429

def end_detail(x0, x1):
    return s3d.at(s3d.box("detail", x1 - x0, DETAIL_Y_TOP - DETAIL_Y_BOTTOM, DETAIL_DEPTH), x=(x0 + x1) / 2, z=0)

body = s3d.at(s3d.cylinder("Part", 2 * BODY_RADIUS, BODY_LENGTH), z=BASE_Z)
side = s3d.box("side cutter", 20.0, SIDE_CUT_Y - SIDE_CUT_Y_BOTTOM, SIDE_CUT_LENGTH)
side = s3d.at(side, x=SIDE_FLAT_X + 10.0, y=(SIDE_CUT_Y + SIDE_CUT_Y_BOTTOM) / 2, z=SIDE_CUT_CENTER_Z + BASE_Z)
s3d.cut(body, side, s3d.transform(s3d.copy(side), mirror="x"))
flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=BODY_LENGTH + BASE_Z)
s3d.join(body, flange)
slot_y = (SLOT_OUTER_Y + SLOT_INNER_Y) / 2
slots = s3d.at(s3d.box("end slot", 2 * SLOT_HALF_WIDTH, SLOT_OUTER_Y - SLOT_INNER_Y, SLOT_DEPTH), y=slot_y, z=BASE_Z)
s3d.cut(body, slots, s3d.transform(s3d.copy(slots), mirror="y"))
s3d.join(body, end_detail(*DETAIL_X_RANGES[0]), end_detail(*DETAIL_X_RANGES[1]))