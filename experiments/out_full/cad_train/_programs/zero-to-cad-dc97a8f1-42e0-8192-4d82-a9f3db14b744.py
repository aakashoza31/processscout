import sand3d as s3d

PLATE_WIDTH = 100
PLATE_DEPTH = 80
PLATE_THICKNESS = 5
RIB_THICKNESS = 4
RIB_HEIGHT = 3
SLOT_WIDTH = 6
SLOT_LENGTH = 30
SLOT_OFFSET = 10
HOLE_DIAMETER = 9
HOLE_SPACING = 20
HOLE_COLUMNS = 7
CHAMFER_SIZE = 0.5

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), RIB_HEIGHT)
rib_inner = s3d.extrude("rib inner", s3d.rect(PLATE_WIDTH - 2 * RIB_THICKNESS, PLATE_DEPTH - 2 * RIB_THICKNESS), RIB_HEIGHT + CHAMFER_SIZE)
rib_inner = s3d.at(rib_inner, z=-CHAMFER_SIZE / 2)
s3d.cut(rib, rib_inner)
rib = s3d.at(rib, z=PLATE_THICKNESS / 2)
s3d.join(plate, rib)
slot_y = -PLATE_DEPTH / 2 + SLOT_OFFSET + SLOT_LENGTH / 2
slot = s3d.box("side slot", PLATE_WIDTH + PLATE_THICKNESS + RIB_HEIGHT, SLOT_WIDTH, PLATE_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_SIZE)
slot = s3d.at(slot, y=slot_y, z=(PLATE_THICKNESS - (PLATE_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_SIZE)) / 2 + PLATE_THICKNESS / 2)
s3d.cut(plate, slot)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, 1, HOLE_SPACING), depth=PLATE_THICKNESS + RIB_HEIGHT)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=1)