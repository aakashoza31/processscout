import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
OVERALL_DEPTH = 30.0
BACK_THICKNESS = 6.0
FRONT_THICKNESS = 6.0
CHANNEL_WIDTH = 45.0
CHANNEL_HEIGHT = 35.0
CHANNEL_CUT_DEPTH = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 6.0
RIB_SPACING = 10.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_EDGE_MARGIN = 10.0
CHAMFER = 1.0

bracket = s3d.box("LEDDriverBracket", OVERALL_WIDTH, OVERALL_HEIGHT, OVERALL_DEPTH)
s3d.pocket(bracket, s3d.rect(CHANNEL_WIDTH, CHANNEL_HEIGHT),
           depth=OVERALL_DEPTH - OVERALL_DEPTH / 3,
           on=bracket.face("top"))
hole_x = OVERALL_WIDTH / 2 - MOUNT_HOLE_EDGE_MARGIN
hole_y = OVERALL_HEIGHT / 2 - MOUNT_HOLE_EDGE_MARGIN
s3d.hole(bracket, MOUNT_HOLE_DIAMETER,
         on=[(-hole_x, -hole_y), (-hole_x, hole_y), (hole_x, -hole_y), (hole_x, hole_y)])
s3d.chamfer(bracket, CHAMFER)