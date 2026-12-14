import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 30.0
ARM_THICKNESS = 8.0
WEB_WIDTH = 12.0
WEB_MARGIN = 4.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 10.0
CHAMFER_DIST = 1.5
HOLE_DIA = 5.0
HOLE_OFFSET_FROM_BASE = 15.0

SIDE_CUT_WIDTH = (LEVER_WIDTH - WEB_WIDTH) / 2.0
RIB_COUNT = int((LEVER_LENGTH - 2 * WEB_MARGIN) // RIB_SPACING)
HOLE_Y = -LEVER_LENGTH / 2 + HOLE_OFFSET_FROM_BASE
CUT_Y_LENGTH = LEVER_LENGTH - 2 * WEB_MARGIN

lever = s3d.extrude("lever", s3d.rect(LEVER_WIDTH, LEVER_LENGTH), ARM_THICKNESS)
left_cut = s3d.at(s3d.box("left cutout", SIDE_CUT_WIDTH, CUT_Y_LENGTH, ARM_THICKNESS * 2), x=-(WEB_WIDTH / 2 + SIDE_CUT_WIDTH / 2), z=-ARM_THICKNESS / 2)
s3d.cut(lever, left_cut)
right_cut = s3d.at(s3d.box("right cutout", SIDE_CUT_WIDTH, CUT_Y_LENGTH, ARM_THICKNESS * 2), x=WEB_WIDTH / 2 + SIDE_CUT_WIDTH / 2, z=-ARM_THICKNESS / 2)
s3d.cut(lever, right_cut)
ribs = s3d.at(s3d.box("ribs", RIB_WIDTH, RIB_HEIGHT, ARM_THICKNESS), on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING).move(x=WEB_WIDTH / 2 + RIB_WIDTH / 2, y=-1))
s3d.join(lever, ribs)
s3d.hole(lever, HOLE_DIA, on=(0, HOLE_Y))
s3d.chamfer(lever, CHAMFER_DIST, edges="side")