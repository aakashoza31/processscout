import sand3d as s3d

BASE_LENGTH = 80
BASE_WIDTH = 30
BASE_THICKNESS = 8
CORNER_RADIUS = 3
SLOT_WIDTH = 8
SLOT_OFFSET_FROM_END = 20
HOLE_DIAMETER = 4
HOLE_SPACING = 20
HOLE_EDGE_OFFSET = 10
RIB_WIDTH = 6
RIB_HEIGHT = 10
RIB_OFFSET = 5
EDGE_CHAMFER = 1

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=CORNER_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, edges="top")
slot_x = -BASE_LENGTH / 2 + SLOT_OFFSET_FROM_END + SLOT_WIDTH / 2
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, BASE_WIDTH - 2 * CORNER_RADIUS, BASE_THICKNESS + 2), x=slot_x)
s3d.cut(base, slot)
hole_count = int((BASE_LENGTH - 2 * HOLE_EDGE_OFFSET) // HOLE_SPACING) + 1
hole_start_x = -BASE_LENGTH / 2 + HOLE_EDGE_OFFSET
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(hole_count, 1, HOLE_SPACING).move(x=hole_start_x))
rib_y = -BASE_WIDTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
rib_a = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, BASE_THICKNESS), y=rib_y, z=-BASE_THICKNESS)
rib_b = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, BASE_THICKNESS), y=-rib_y, z=-BASE_THICKNESS)
central = s3d.at(s3d.box("Central rib", RIB_WIDTH, BASE_WIDTH - 2 * RIB_OFFSET, BASE_THICKNESS), z=-BASE_THICKNESS)
s3d.join(base, rib_a, rib_b, central)