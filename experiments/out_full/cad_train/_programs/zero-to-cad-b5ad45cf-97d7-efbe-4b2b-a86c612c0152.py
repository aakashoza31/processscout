import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
EDGE_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 10.0
VENT_HOLE_DIAMETER = 12.0
VENT_ROWS = 3
VENT_COLS = 5
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0
RIB_OFFSET = 8.0
CHAMFER_DISTANCE = 0.5

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS), z=RIB_HEIGHT)
vent_spacing_x = (PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET) / (VENT_COLS - 1)
vent_spacing_y = (PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET) / (VENT_ROWS - 1)
vents = s3d.grid(VENT_COLS, VENT_ROWS, vent_spacing_x, vent_spacing_y)
s3d.hole(plate, VENT_HOLE_DIAMETER, on=vents)
rib_length = PLATE_LENGTH - 2 * RIB_OFFSET
num_ribs = int((PLATE_WIDTH - 2 * RIB_OFFSET) / RIB_SPACING) + 1
rib_frames = s3d.grid(1, num_ribs, 0, RIB_SPACING).move(y=-RIB_OFFSET / 2)
ribs = s3d.at(s3d.box("Rib", rib_length, RIB_WIDTH, RIB_HEIGHT), on=rib_frames)
s3d.join(plate, ribs)