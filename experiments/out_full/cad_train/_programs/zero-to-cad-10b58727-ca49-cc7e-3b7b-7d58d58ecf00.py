import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 60
PLATE_THICKNESS = 5
LATTICE_SPACING = 12
LATTICE_WIDTH = 4
HOLE_DIAMETER = 6
CHAMFER_DISTANCE = 0.8
HOLE_OFFSET_Y = 15

base = s3d.extrude("Base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
slot_count = int(PLATE_LENGTH / (LATTICE_SPACING * 2))
slot_spacing = LATTICE_SPACING * 2
slot_length = PLATE_WIDTH - 2 * HOLE_OFFSET_Y
slot = s3d.extrude("Slot", s3d.rect(LATTICE_WIDTH, slot_length, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS * 2, both=True)
slots = s3d.at(slot, on=s3d.grid(slot_count, 1, slot_spacing))
s3d.cut(base, *slots)
s3d.hole(base, HOLE_DIAMETER, on=[(-PLATE_LENGTH / 4, 0), (0, 0), (PLATE_LENGTH / 4, 0)])