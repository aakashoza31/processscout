import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
CORNER_RADIUS = 5.0
SHELL_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 2.0
RIB_SPACING = 8.0
OPENING_DIAMETER = 30.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 12.0
OUTER_FILLET_RADIUS = 1.5
OPENING_CHAMFER = 0.8

plate = s3d.extrude("parametric_ribbed_plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), SHELL_THICKNESS)
s3d.hole(plate, OPENING_DIAMETER, csk=(OPENING_DIAMETER + 2 * OPENING_CHAMFER, 90))
mount_x = OUTER_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(-mount_x, 0), (mount_x, 0)], csk=(MOUNT_HOLE_DIAMETER + 2 * OPENING_CHAMFER, 90))

bottom_ribs = s3d.at(s3d.box("bottom_edge_ribs", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(8, 2, (OUTER_WIDTH - 2 * CORNER_RADIUS) / 9, OUTER_HEIGHT - 2 * CORNER_RADIUS + RIB_WIDTH), z=0)
side_ribs = s3d.at(s3d.box("side_edge_ribs", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 6, OUTER_WIDTH - 2 * CORNER_RADIUS - RIB_WIDTH, (OUTER_HEIGHT - 2 * CORNER_RADIUS) / 7), z=0)
s3d.join(plate, bottom_ribs, side_ribs)