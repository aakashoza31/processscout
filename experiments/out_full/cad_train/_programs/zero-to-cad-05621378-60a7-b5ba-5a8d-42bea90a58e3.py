import sand3d as s3d

TOTAL_LENGTH = 60.0
TOTAL_WIDTH = 40.0
THICKNESS = 6.0
LEG_THICKNESS = 12.0
RIB_HEIGHT = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
INSERT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 8.0

inner_length = TOTAL_LENGTH - LEG_THICKNESS
inner_width = TOTAL_WIDTH - LEG_THICKNESS
clearance = THICKNESS + RIB_HEIGHT
hole_clearance = THICKNESS + RIB_HEIGHT + 2.0

base = s3d.box("Base", TOTAL_LENGTH, TOTAL_WIDTH, THICKNESS)
opening = s3d.at(s3d.box("Base opening", inner_length, inner_width, clearance), z=0)
s3d.cut(base, opening)
vertical_rib = s3d.at(s3d.box("Vertical rib", LEG_THICKNESS, TOTAL_WIDTH, RIB_HEIGHT), x=-TOTAL_LENGTH / 2 + LEG_THICKNESS / 2)
horizontal_rib = s3d.at(s3d.box("Horizontal rib", TOTAL_LENGTH, LEG_THICKNESS, RIB_HEIGHT), y=-TOTAL_WIDTH / 2 + LEG_THICKNESS / 2)
s3d.join(base, vertical_rib, horizontal_rib)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)

insert_x = TOTAL_LENGTH / 2 - LEG_THICKNESS / 2 - MOUNT_HOLE_OFFSET
insert_y = -TOTAL_WIDTH / 2 + LEG_THICKNESS / 2 + MOUNT_HOLE_OFFSET
s3d.hole(base, INSERT_HOLE_DIAMETER, on=(insert_x, insert_y), depth=hole_clearance)
mount_y = TOTAL_WIDTH / 2 - LEG_THICKNESS / 2
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, TOTAL_LENGTH - 2 * MOUNT_HOLE_OFFSET).move(y=mount_y))
mount_x = TOTAL_LENGTH / 2 - LEG_THICKNESS / 2
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(1, 2, TOTAL_WIDTH - 2 * MOUNT_HOLE_OFFSET).move(x=mount_x))