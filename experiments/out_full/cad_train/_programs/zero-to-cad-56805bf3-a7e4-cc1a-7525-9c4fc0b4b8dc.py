import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 10.0
NUM_RIBS = 5
CENTRAL_HOLE_DIAMETER = 20.0
SLOT_WIDTH = 5.0
SLOT_LENGTH_Y = 25.0
SLOT_LENGTH_X = 30.0
EDGE_CLEARANCE = 8.0
CHAMFER_SIZE = 0.8

plate = s3d.at(s3d.box("parametric_plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS), z=RIB_HEIGHT)
ribs = s3d.at(
    s3d.box("rib", RIB_WIDTH, PLATE_DEPTH, RIB_HEIGHT),
    on=s3d.grid(NUM_RIBS, 1, RIB_WIDTH + RIB_SPACING).move(x=-RIB_WIDTH / 2 - RIB_SPACING / 2 + 3),
)
s3d.join(plate, ribs)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
vertical_x = -PLATE_WIDTH / 2 + EDGE_CLEARANCE + SLOT_WIDTH / 2
vertical_y = -PLATE_DEPTH / 2 + EDGE_CLEARANCE + SLOT_LENGTH_Y / 2
horizontal_x = -PLATE_WIDTH / 2 + EDGE_CLEARANCE + SLOT_LENGTH_X / 2
horizontal_y = -PLATE_DEPTH / 2 + EDGE_CLEARANCE + SLOT_WIDTH / 2
cutter_depth = PLATE_THICKNESS + 2 * (PLATE_THICKNESS + RIB_HEIGHT)
slot_vertical = s3d.at(s3d.box("vertical_slot", SLOT_WIDTH, SLOT_LENGTH_Y, cutter_depth), x=vertical_x, y=vertical_y, z=PLATE_THICKNESS + RIB_HEIGHT / 2)
slot_horizontal = s3d.at(s3d.box("horizontal_slot", SLOT_LENGTH_X, SLOT_WIDTH, cutter_depth), x=horizontal_x, y=horizontal_y, z=PLATE_THICKNESS + RIB_HEIGHT / 2)
s3d.cut(plate, slot_vertical, slot_horizontal)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")