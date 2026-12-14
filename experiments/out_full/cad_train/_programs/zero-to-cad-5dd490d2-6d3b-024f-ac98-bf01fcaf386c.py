import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
SPLIT_WIDTH = 2.0
PIN_HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_SPACING = 12.0

left = s3d.extrude("left plate", s3d.poly([(-39,-30),(-3,-30),(-2,-29),(-2,29),(-3,30),(-39,30),(-40,29),(-40,-29)]), PLATE_THICKNESS)
right = s3d.extrude("right plate", s3d.poly([(39,-30),(3,-30),(2,-29),(2,29),(3,30),(39,30),(40,29),(40,-29)]), PLATE_THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING))
plate = s3d.join(left, right, ribs)
s3d.hole(plate, PIN_HOLE_DIAMETER, on=(0,0))
