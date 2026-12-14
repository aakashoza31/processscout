import sand3d as s3d

OVERALL_LENGTH = 80
OVERALL_WIDTH = 50
THICKNESS = 8
RIB_WIDTH = 20
RIB_HEIGHT = 10
HOLE_DIAMETER = 6
HOLE_OFFSET_X = 30
HOLE_OFFSET_Y = 20
CHAMFER_DIST = 2
SIDE_RIB_WIDTH = 5
SIDE_RIB_HEIGHT = 3
SLOT_WIDTH = 3
SLOT_LENGTH = OVERALL_LENGTH * 0.6

base = s3d.extrude("base", s3d.rect(OVERALL_LENGTH, OVERALL_WIDTH, chamfer=CHAMFER_DIST), THICKNESS)
central_rib = s3d.at(s3d.box("central rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=THICKNESS)
side_rib_y = OVERALL_WIDTH / 2 - SIDE_RIB_WIDTH / 2
side_rib = s3d.at(s3d.box("side rib", OVERALL_LENGTH - 2 * CHAMFER_DIST, SIDE_RIB_WIDTH, SIDE_RIB_HEIGHT), y=-side_rib_y, z=THICKNESS)
other_side_rib = s3d.at(s3d.copy(side_rib), y=side_rib_y)
s3d.join(base, central_rib, side_rib, other_side_rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
slot_cutter = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS / 2)
s3d.cut(base, slot_cutter)