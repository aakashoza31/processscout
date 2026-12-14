import sand3d as s3d

HUB_RADIUS = 30
HUB_THICKNESS = 12
RIM_OUTER_RADIUS = 45
RIM_THICKNESS = 5
TAB_WIDTH = 15
TAB_HEIGHT = 8
BOLT_HOLE_DIA = 6
BOLT_PATTERN_RADIUS = (HUB_RADIUS + RIM_OUTER_RADIUS) / 2
NUM_BOLT_HOLES = 3
FILLET_RADIUS = 2
CHAMFER_SIZE = 0.8
POCKET_WIDTH = 20
POCKET_HEIGHT = 10
POCKET_DEPTH = 4
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 35
RELIEF_CUT_DEPTH = 3
RELIEF_CUT_WIDTH = 12
RELIEF_CUT_HEIGHT = 6
RIB_THICKNESS = 3
RIB_WIDTH = HUB_RADIUS * 2
SHAFT_BORE_DIA = 10

result = s3d.cylinder("rim_and_hub", RIM_OUTER_RADIUS * 2, HUB_THICKNESS)
s3d.hole(result, BOLT_HOLE_DIA, on=s3d.ring(NUM_BOLT_HOLES, BOLT_PATTERN_RADIUS), csk=(BOLT_HOLE_DIA + 2 * CHAMFER_SIZE, 90))
s3d.hole(result, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.hole(result, SHAFT_BORE_DIA)
pocket_tool = s3d.extrude("weight_reduction_pocket", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), POCKET_DEPTH + 2, on=s3d.Frame((0, 0, HUB_THICKNESS - POCKET_DEPTH)))
s3d.cut(result, pocket_tool)
relief_tool = s3d.extrude("side_relief", s3d.rect(RELIEF_CUT_WIDTH, RELIEF_CUT_HEIGHT), RELIEF_CUT_DEPTH + 2, on=s3d.Frame((0, -RELIEF_CUT_DEPTH, (HUB_THICKNESS - RELIEF_CUT_HEIGHT) / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.cut(result, relief_tool)
horizontal_rib = s3d.extrude("horizontal_rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_THICKNESS, on=s3d.Frame((0, 0, HUB_THICKNESS - RIB_THICKNESS)))
vertical_rib = s3d.extrude("vertical_rib", s3d.rect(RIB_THICKNESS, RIB_WIDTH), RIB_THICKNESS, on=s3d.Frame((0, 0, HUB_THICKNESS - RIB_THICKNESS)))
s3d.join(result, horizontal_rib, vertical_rib)