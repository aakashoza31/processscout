import sand3d as s3d

KNOB_RADIUS = 20.0
KNOB_HEIGHT = 50.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 6.0
SLOT_THICKNESS = WALL_THICKNESS
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 24.0
HOLE_SPACING_Y = 20.0

body = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
slot = s3d.box("Longitudinal slot", SLOT_WIDTH, SLOT_THICKNESS, KNOB_HEIGHT + 2 * CHAMFER_SIZE)
s3d.at(slot, z=-CHAMFER_SIZE)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))