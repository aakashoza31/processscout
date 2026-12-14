import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 5.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 40.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 3.0
RIB_SPACING = 12.0
USABLE_WIDTH = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET
RIB_COUNT = int(USABLE_WIDTH // RIB_SPACING)

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH + RIB_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS)
s3d.cut(plate, slot_tool)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
rib_tool = s3d.extrude("rib pocket cutter", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH / 3)
rib_tools = s3d.at(rib_tool, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(x=-RIB_SPACING / 3), z=PLATE_THICKNESS - RIB_DEPTH / 3)
s3d.cut(plate, rib_tools)
s3d.chamfer(plate, CHAMFER_DIST, edges="bottom")