import sand3d as s3d
SPACER_WIDTH = 80.0
SPACER_LENGTH = 30.0
SPACER_THICKNESS = 10.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 8.0
RIB_SPACING = 12.0
RIB_COUNT_EACH_SIDE = 2
HOLE_DIAMETER = 12.0
CHAMFER_DISTANCE = 1.0

spacer = s3d.extrude("spacer", s3d.rect(SPACER_WIDTH, SPACER_LENGTH, chamfer=CHAMFER_DISTANCE), SPACER_THICKNESS)
rib_tool = s3d.extrude("rib", s3d.rect(RIB_WIDTH, SPACER_LENGTH, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
left_ribs = s3d.at(s3d.copy(rib_tool), on=s3d.grid(RIB_COUNT_EACH_SIDE, 1, RIB_WIDTH + RIB_SPACING).move(x=-26), z=SPACER_THICKNESS)
right_ribs = s3d.at(rib_tool, on=s3d.grid(RIB_COUNT_EACH_SIDE, 1, RIB_WIDTH + RIB_SPACING).move(x=26), z=SPACER_THICKNESS)
s3d.join(spacer, left_ribs, right_ribs)
s3d.hole(spacer, HOLE_DIAMETER)
