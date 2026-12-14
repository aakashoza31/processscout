import sand3d as s3d

OVERALL_WIDTH = 100.0
OVERALL_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
EDGE_FILLET_RADIUS = 0.6
HEX_RADIUS = 5.0
HEX_SPACING_X = 15.0
HEX_SPACING_Y = 13.0
HEX_ROWS = 4
HEX_COLS = 5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_EDGE_OFFSET = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 10.0
RIB_EXTRA_THICKNESS = 3.0

plate = s3d.extrude("plate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
mount_x = OVERALL_WIDTH / 2 - MOUNT_EDGE_OFFSET
mount_y = OVERALL_HEIGHT / 2 - MOUNT_EDGE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((mount_x, mount_y, 0)), s3d.Frame((-mount_x, mount_y, 0)), s3d.Frame((mount_x, -mount_y, 0)), s3d.Frame((-mount_x, -mount_y, 0))])
vent_tool = s3d.extrude("hex vent", s3d.polygon(6, HEX_RADIUS * 2), PLATE_THICKNESS + PLATE_THICKNESS)
vent_frames = s3d.grid(HEX_COLS, HEX_ROWS, HEX_SPACING_X, HEX_SPACING_Y).move(z=-PLATE_THICKNESS / 2)
s3d.cut(plate, s3d.at(vent_tool, on=vent_frames))
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_EXTRA_THICKNESS)
ribs = s3d.at(rib, on=[s3d.Frame((0, OVERALL_HEIGHT / 4, PLATE_THICKNESS)), s3d.Frame((0, -OVERALL_HEIGHT / 4, PLATE_THICKNESS)), s3d.Frame((OVERALL_WIDTH / 4, 0, PLATE_THICKNESS)), s3d.Frame((-OVERALL_WIDTH / 4, 0, PLATE_THICKNESS))])
s3d.join(plate, ribs)