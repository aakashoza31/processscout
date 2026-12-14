import sand3d as s3d

BASE_WIDTH = 44.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 6.0
PROTRUSION_WIDTH = 12.0
PROTRUSION_OFFSET = 0.0
CHAMFER_SIZE = 1.5
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 15.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0
HOLE_EDGE_OFFSET = 8.0

plate_width = BASE_WIDTH + PROTRUSION_OFFSET + PROTRUSION_WIDTH
plate = s3d.extrude("Part", s3d.rect(plate_width, BASE_DEPTH), BASE_THICKNESS)
boolean_extra = BASE_THICKNESS / 10
slot = s3d.box("slot tool", BASE_THICKNESS + boolean_extra, SLOT_WIDTH, SLOT_HEIGHT)
slot = s3d.at(slot, x=plate_width / 2 - BASE_THICKNESS / 2 + boolean_extra / 2, z=BASE_THICKNESS / 2 - SLOT_HEIGHT / 2)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, edges="all")
hole_array_center_x = -BASE_WIDTH / 2 + HOLE_EDGE_OFFSET - (PROTRUSION_WIDTH + PROTRUSION_OFFSET) / 2
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(x=hole_array_center_x))