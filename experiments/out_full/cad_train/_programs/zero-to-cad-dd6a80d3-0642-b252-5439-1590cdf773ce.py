import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
BLIND_HOLE_DIAMETER = 7.0
BLIND_HOLE_DEPTH = 3.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
GRID_MARGIN_X = 10.0
GRID_MARGIN_Y = 10.0
NUM_ROWS = 6
NUM_COLS = 8
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_SPACING = 25.0
CONNECTOR_ROWS = 2
CONNECTOR_MARGIN = 8.0
CHAMFER_DISTANCE = 0.8
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0

plate = s3d.at(s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS), z=2)
s3d.chamfer(plate, CHAMFER_DISTANCE)
hole_frames = s3d.grid(5, 1, HOLE_SPACING_X).move(y=-8, z=7) + s3d.grid(4, 1, HOLE_SPACING_X).move(y=4, z=7) + s3d.grid(5, 1, HOLE_SPACING_X).move(y=16, z=7)
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=hole_frames)
slots = s3d.extrude("connector slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PANEL_THICKNESS)
slot_frames = [s3d.Frame((-19.5, 22, 2)), s3d.Frame((5.5, 22, 2)), s3d.Frame((-19.5, -3, 2)), s3d.Frame((5.5, -3, 2))]
slots = s3d.at(slots, on=slot_frames)
s3d.cut(plate, slots)
rib_x = s3d.at(s3d.box("horizontal rib", PANEL_WIDTH - 10, RIB_WIDTH, RIB_THICKNESS), z=0)
rib_y = s3d.at(s3d.box("vertical rib", RIB_WIDTH, PANEL_HEIGHT - 10, RIB_THICKNESS), z=0)
s3d.join(plate, rib_x, rib_y)