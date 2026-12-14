import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
EDGE_FILLET = 1.5
L_FRAME_THICKNESS = 4.0
L_FRAME_HEIGHT = 8.0
L_FRAME_EXTENSION_Y = 40.0
L_FRAME_EXTENSION_X = 30.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = BASE_WIDTH - 10.0
SLOT_SPACING = 25.0
SCREW_HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.5
CORNER_OFFSET = 10.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET), BASE_THICKNESS)
vertical_y = BASE_WIDTH / 2 - L_FRAME_EXTENSION_Y / 2
horizontal_x = L_FRAME_EXTENSION_X / 2 - L_FRAME_THICKNESS / 2
horizontal_y = BASE_WIDTH / 2 - L_FRAME_EXTENSION_Y + L_FRAME_THICKNESS / 2
vertical = s3d.at(s3d.box("vertical frame", L_FRAME_THICKNESS, L_FRAME_EXTENSION_Y, L_FRAME_HEIGHT), y=vertical_y, z=BASE_THICKNESS)
horizontal = s3d.at(s3d.box("horizontal frame", L_FRAME_EXTENSION_X, L_FRAME_THICKNESS, L_FRAME_HEIGHT), x=horizontal_x, y=horizontal_y, z=BASE_THICKNESS)
s3d.chamfer(vertical, CHAMFER_SIZE, edges="side", angle=45)
s3d.chamfer(horizontal, CHAMFER_SIZE, edges="side", angle=45)
s3d.join(base, vertical, horizontal)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=BASE_THICKNESS, on=s3d.grid(3, 1, SLOT_SPACING))
s3d.hole(base, SCREW_HOLE_DIAMETER, depth=BASE_THICKNESS + L_FRAME_HEIGHT, on=s3d.grid(2, 2, 2 * CORNER_OFFSET, 2 * CORNER_OFFSET))