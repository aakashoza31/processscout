import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
CHAMFER_SIZE = 0.5
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
HOLE_COLS = 7
HOLE_ROWS = 2
BLIND_HOLE_DIAMETER = 4.0
BLIND_HOLE_DEPTH = 3.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_MARGIN = RIB_WIDTH / 2.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y).move(z=PLATE_THICKNESS))
slots = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 3)
s3d.cut(plate, s3d.at(slots, on=s3d.grid(HOLE_COLS - 1, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y).move(z=-PLATE_THICKNESS)))

rib_x_length = PLATE_WIDTH - 2 * RIB_MARGIN
rib_y_length = PLATE_DEPTH - 2 * RIB_MARGIN
rib_offset_y = PLATE_DEPTH / 2 - RIB_WIDTH / 2
rib_offset_x = PLATE_WIDTH / 2 - RIB_WIDTH / 2
rib_long = s3d.box("long rib", rib_x_length, RIB_WIDTH, RIB_HEIGHT)
rib_short = s3d.box("short rib", RIB_WIDTH, rib_y_length, RIB_HEIGHT)
ribs = [s3d.at(rib_long, y=rib_offset_y, z=PLATE_THICKNESS), s3d.at(s3d.copy(rib_long), y=-rib_offset_y, z=PLATE_THICKNESS), s3d.at(rib_short, x=rib_offset_x, z=PLATE_THICKNESS), s3d.at(s3d.copy(rib_short), x=-rib_offset_x, z=PLATE_THICKNESS)]
s3d.join(plate, ribs)