import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_BAR_WIDTH = 12.0
FRAME_BAR_THICKNESS = 8.0
RIB_WIDTH = 4.0
RIB_DEPTH = 3.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5
HOLE_OFFSET_Y = -BASE_WIDTH / 2 + 15.0
FILLET_RADIUS = 0.5

base = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
vertical_bar = s3d.at(s3d.box("VerticalBar", FRAME_BAR_WIDTH, BASE_LENGTH, FRAME_BAR_THICKNESS), z=BASE_THICKNESS)
horizontal_bar = s3d.at(s3d.box("HorizontalBar", BASE_WIDTH, FRAME_BAR_WIDTH, FRAME_BAR_THICKNESS), z=BASE_THICKNESS)
s3d.join(base, vertical_bar, horizontal_bar)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.pocket(base, s3d.rect(RIB_WIDTH, RIB_WIDTH), depth=RIB_DEPTH, on=s3d.grid(2, 2, BASE_LENGTH - RIB_WIDTH, BASE_WIDTH - RIB_WIDTH).offset(0))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))