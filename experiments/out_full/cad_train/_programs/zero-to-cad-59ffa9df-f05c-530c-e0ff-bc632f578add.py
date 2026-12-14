import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
POCKET_MARGIN = 10.0
POCKET_DEPTH = 3.0
VENT_HOLE_DIAMETER = 3.0
VENT_SPACING = 10.0
VENT_MARGIN = 15.0
HEX_PITCH = 12.0
HEX_DEPTH = 1.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 0.5

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE)
pocket_profile = s3d.rect(PLATE_LENGTH - 2 * POCKET_MARGIN, PLATE_WIDTH - 2 * POCKET_MARGIN)
s3d.pocket(plate, pocket_profile, depth=PLATE_THICKNESS - POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, VENT_HOLE_DIAMETER, on=s3d.grid(8, 6, VENT_SPACING, VENT_SPACING).move(x=-PLATE_LENGTH/2 + VENT_MARGIN, y=-PLATE_WIDTH/2 + VENT_MARGIN))
hex_recess = s3d.extrude("hex recess", s3d.polygon(6, HEX_PITCH / 2), HEX_DEPTH)
s3d.cut(plate, s3d.at(hex_recess, on=plate.face("bottom"), z=CHAMFER_SIZE - HEX_DEPTH))