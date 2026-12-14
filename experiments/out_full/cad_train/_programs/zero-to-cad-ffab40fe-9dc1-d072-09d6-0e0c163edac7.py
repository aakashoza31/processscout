import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
HOLE_GRID_SPACING_X = 25.0
HOLE_GRID_SPACING_Y = 25.0
HOLE_GRID_COUNT_X = 3
HOLE_GRID_COUNT_Y = 2
SQUARE_HOLE_SIZE = 8.0
SQUARE_HOLE_ROTATION = 45.0
HEX_HOLE_DIAMETER = 12.0
HEX_HOLE_SPACING = 30.0
HEX_HOLE_ROWS = 2
HEX_HOLE_COLUMNS = 3
RIB_HEIGHT = 5.0
RIB_WIDTH = 10.0
RIB_OFFSET = 20.0
CHAMFER_DISTANCE = 2.0

CUTTER_EXTRA_DEPTH = PLATE_THICKNESS + RIB_HEIGHT + 2.0
RIB_LENGTH = PLATE_LENGTH

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
plate = s3d.at(plate, y=-15.0)
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), CUTTER_EXTRA_DEPTH)
slot = s3d.at(slot, y=-15.0, z=-1.0)
s3d.cut(plate, slot)

squares = s3d.extrude("square cutters", s3d.rect(SQUARE_HOLE_SIZE, SQUARE_HOLE_SIZE), CUTTER_EXTRA_DEPTH)
squares = s3d.at(squares, rz=SQUARE_HOLE_ROTATION, z=-1.0)
square_frames = s3d.grid(HOLE_GRID_COUNT_X, HOLE_GRID_COUNT_Y, HOLE_GRID_SPACING_X, HOLE_GRID_SPACING_Y).move(y=-15.0)
s3d.cut(plate, s3d.at(squares, on=square_frames))

hexes = s3d.extrude("hex cutters", s3d.polygon(6, HEX_HOLE_DIAMETER), CUTTER_EXTRA_DEPTH)
hexes = s3d.at(hexes, z=-1.0)
hex_frames = s3d.grid(HEX_HOLE_COLUMNS, HEX_HOLE_ROWS, HEX_HOLE_SPACING, HEX_HOLE_SPACING).move(x=17.5, y=15.0-15.0)
s3d.cut(plate, s3d.at(hexes, on=hex_frames))

rib = s3d.box("reinforcement rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, y=5.0, z=PLATE_THICKNESS)
s3d.join(plate, rib)