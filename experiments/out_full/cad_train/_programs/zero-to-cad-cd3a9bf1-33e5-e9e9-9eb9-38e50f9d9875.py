import sand3d as s3d

WIDTH = 70
DEPTH = 40
HEIGHT = 20
WALL_THICKNESS = 3
CRADLE_RADIUS = 15
CRADLE_DEPTH = 5
SCREW_HOLE_DIAMETER = 5
CHAMFER_SIZE = 6
RIB_WIDTH = 8
RIB_HEIGHT = 4
RIB_SPACING = 12
RIB_COUNT = 4
SLOT_WIDTH = 6
SLOT_LENGTH = 20
SLOT_OFFSET = 10

base = s3d.extrude("Part", s3d.poly([(-WIDTH / 2 + CHAMFER_SIZE, -DEPTH / 2), (WIDTH / 2 - CHAMFER_SIZE, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2 + CHAMFER_SIZE), (WIDTH / 2, DEPTH / 2 - CHAMFER_SIZE), (WIDTH / 2 - CHAMFER_SIZE, DEPTH / 2), (-WIDTH / 2 + CHAMFER_SIZE, DEPTH / 2), (-WIDTH / 2, DEPTH / 2 - CHAMFER_SIZE), (-WIDTH / 2, -DEPTH / 2 + CHAMFER_SIZE)]), HEIGHT)

cradle = s3d.cylinder("cradle tool", CRADLE_RADIUS * 2, CRADLE_DEPTH + 1)
cradle = s3d.at(cradle, x=0, y=DEPTH / 2 - WALL_THICKNESS - CRADLE_RADIUS, z=HEIGHT - CRADLE_DEPTH)
s3d.cut(base, cradle)

rib_tool = s3d.box("rib tool", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT + 1)
rib_frames = s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(y=DEPTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2, z=HEIGHT - (RIB_HEIGHT + 1) / 2)
rib_frames = [frame.move(x=-WIDTH / 2 + RIB_SPACING + (i - (RIB_COUNT - 1) / 2) * RIB_SPACING) for i, frame in enumerate(rib_frames)]
s3d.cut(base, s3d.at(rib_tool, on=rib_frames))

slot_tool = s3d.box("slot tool", SLOT_WIDTH, SLOT_LENGTH, WALL_THICKNESS)
slot_tool = s3d.at(slot_tool, x=-WIDTH / 2 + SLOT_OFFSET, y=0, z=HEIGHT / 2 - WALL_THICKNESS)
s3d.cut(base, slot_tool)

s3d.hole(base, SCREW_HOLE_DIAMETER, depth=HEIGHT, on=[(-WIDTH / 2 + 10, -DEPTH / 2 + 10), (WIDTH / 2 - 10, -DEPTH / 2 + 10)])