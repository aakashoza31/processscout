import sand3d as s3d

BODY_WIDTH = 80.0
BODY_DEPTH = 50.0
BODY_HEIGHT = 30.0
PLATE_MARGIN = 10.0
PLATE_THICKNESS = 5.0
CENTRAL_BORE_DIAMETER = 15.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 12.0
VENT_COLS = 4
VENT_ROWS = 3
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

plate_width = BODY_WIDTH - 2 * PLATE_MARGIN
plate_depth = BODY_DEPTH - 2 * PLATE_MARGIN
vent_spacing_x = (plate_width - VENT_COLS * VENT_SLOT_WIDTH) / (VENT_COLS + 1)
body = s3d.box("result", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="side")
pocket = s3d.at(s3d.box("pocket", plate_width, plate_depth, PLATE_THICKNESS), z=BODY_HEIGHT - PLATE_THICKNESS)
s3d.cut(body, pocket)
s3d.hole(body, CENTRAL_BORE_DIAMETER)
vents = s3d.at(s3d.box("vent", VENT_SLOT_WIDTH, BODY_HEIGHT, VENT_SLOT_HEIGHT), on=s3d.grid(VENT_COLS, 1, VENT_SLOT_WIDTH + vent_spacing_x), y=BODY_DEPTH / 2 - BODY_HEIGHT / 2, z=(BODY_HEIGHT - VENT_SLOT_HEIGHT) / 2)
s3d.cut(body, vents)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=45)