import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
THICKNESS = 10.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 20.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_COUNT = 3
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0

part = s3d.at(s3d.box("Part", WIDTH, DEPTH, THICKNESS), z=RIB_THICKNESS)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH + THICKNESS, THICKNESS + THICKNESS), y=DEPTH / 2 - SLOT_DEPTH / 2 + THICKNESS / 2, z=RIB_THICKNESS)
part = s3d.cut(part, slot)
rib_count = int(WIDTH // RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-RIB_SPACING / 6), z=0)
part = s3d.join(part, ribs)
s3d.hole(part, HOLE_DIAMETER, depth=THICKNESS + THICKNESS, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=-HOLE_SPACING / 2))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")