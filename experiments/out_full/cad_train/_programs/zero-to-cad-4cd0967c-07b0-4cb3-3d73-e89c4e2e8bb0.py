import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 5.0
CORNER_CHAMFER = 0.8
SLOT_LENGTH = 40.0
SLOT_WIDTH = 8.0
TAB_NECK_LENGTH = 10.0
TAB_NECK_WIDTH = 4.0
SPRING_RADIUS = 12.0
SPRING_WIDTH = TAB_NECK_WIDTH

plate = s3d.at(s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), x=-12)
s3d.chamfer(plate, CORNER_CHAMFER)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top").move(x=0))
neck = s3d.at(s3d.box("tab neck", TAB_NECK_LENGTH, TAB_NECK_WIDTH, PLATE_THICKNESS), x=33)
path = s3d.spline([(38, 0), (44, 6), (50, 12)], tangents=((1, 1), (1, 1)))
spring = s3d.sweep("spring", s3d.rect(SPRING_WIDTH, PLATE_THICKNESS), path)
s3d.join(plate, neck, spring)