import sand3d as s3d
PLATE_SIDE = 80.0
PLATE_THICKNESS = 8.0
SLOT_WIDTH = 30.0
SLOT_THICKNESS = 5.0
FILLET_RADIUS = 4.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 4.0
HOLE_GRID_SPACING = 30.0
HOLE_GRID_COUNT = 2
plate = s3d.extrude("Plate", s3d.rect(PLATE_SIDE, PLATE_SIDE, r=FILLET_RADIUS), PLATE_THICKNESS)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_THICKNESS, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS + PLATE_THICKNESS)
slot = s3d.at(slot, z=-PLATE_THICKNESS / 2)
slot_diagonal = s3d.transform(s3d.copy(slot), rz=45)
s3d.cut(plate, slot, slot_diagonal)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_GRID_COUNT, HOLE_GRID_COUNT, HOLE_GRID_SPACING, HOLE_GRID_SPACING))