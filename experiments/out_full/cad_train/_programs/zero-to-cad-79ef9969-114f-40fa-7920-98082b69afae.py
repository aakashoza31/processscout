import sand3d as s3d

HEX_FLAT = 80.0
HEX_THICKNESS = 20.0
SHAFT_DIA = 15.0
CLEARANCE_HOLE_DIA = 5.5
CLEARANCE_GRID_SPACING = 30.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = HEX_THICKNESS / 2

plate = s3d.extrude("Hexagonal plate", s3d.polygon(6, HEX_FLAT), HEX_THICKNESS)
s3d.hole(plate, SHAFT_DIA)
s3d.hole(plate, CLEARANCE_HOLE_DIA, on=s3d.grid(2, 2, CLEARANCE_GRID_SPACING, CLEARANCE_GRID_SPACING))
slot = s3d.box("Side slot", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.at(slot, x=HEX_FLAT * 0.433 - SLOT_DEPTH / 2, y=20.0, z=-HEX_THICKNESS / 2)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")