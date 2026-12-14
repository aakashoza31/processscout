import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
PIVOT_RADIUS = 10.0
PIVOT_OFFSET = 15.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 4.0
HOLE_SPACING = 12.0
NUM_HOLES = 6
CHAMFER_SIZE = 0.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 12.0
RIB_OFFSET = 4.0

rectangle_height = ARM_LENGTH - 2 * PIVOT_RADIUS
rectangle_center_y = -ARM_LENGTH / 2 + PIVOT_RADIUS
circle_center_y = rectangle_center_y + ARM_LENGTH / 2 - PIVOT_RADIUS
body = s3d.extrude("arm", s3d.rect(ARM_WIDTH, rectangle_height), ARM_THICKNESS, on=s3d.Frame((0, rectangle_center_y, 0)))
round_end = s3d.at(s3d.cylinder("round end", 2 * PIVOT_RADIUS, ARM_THICKNESS), x=0, y=circle_center_y)
s3d.join(body, round_end)
start_y = -ARM_LENGTH / 2 + PIVOT_RADIUS + HOLE_SPACING
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(y=start_y).move(z=ARM_THICKNESS))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, ARM_THICKNESS), x=-ARM_WIDTH / 2 + RIB_OFFSET)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_SIZE, edges="side")