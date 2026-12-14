import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 3.0
RIB_SPACING = 20.0
HEX_RADIUS = 3.0
HEX_PATTERN_RADIUS = 30.0
HEX_COUNT = 12
CHAMFER_SIZE = 0.5
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_SPACING = 20.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
plate = s3d.join(plate, s3d.at(s3d.copy(plate), y=PLATE_DEPTH / 2 - RIB_SPACING))
plate = s3d.join(plate, s3d.at(s3d.copy(plate), y=-(PLATE_DEPTH / 2 - RIB_SPACING)))
plate = s3d.join(plate, s3d.at(s3d.copy(plate), x=PLATE_WIDTH / 2 - RIB_SPACING))
plate = s3d.join(plate, s3d.at(s3d.copy(plate), x=-(PLATE_WIDTH / 2 - RIB_SPACING)))

rib_a = s3d.box("horizontal rib", PLATE_WIDTH - 2 * RIB_SPACING, RIB_THICKNESS, RIB_HEIGHT)
rib_b = s3d.box("vertical rib", RIB_THICKNESS, PLATE_DEPTH - 2 * RIB_SPACING, RIB_HEIGHT)
ribs = s3d.at(rib_a, y=-2 * (PLATE_DEPTH / 2 - RIB_SPACING), z=PLATE_THICKNESS)
ribs = s3d.join(ribs, s3d.at(s3d.copy(rib_a), y=2 * (PLATE_DEPTH / 2 - RIB_SPACING), z=PLATE_THICKNESS))
ribs = s3d.join(ribs, s3d.at(s3d.copy(rib_b), x=-2 * (PLATE_WIDTH / 2 - RIB_SPACING), z=PLATE_THICKNESS))
ribs = s3d.join(ribs, s3d.at(rib_b, x=2 * (PLATE_WIDTH / 2 - RIB_SPACING), z=PLATE_THICKNESS))
plate = s3d.join(plate, ribs)

cut_height = PLATE_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_SIZE
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, 2 * HEX_RADIUS), cut_height)
plate = s3d.cut(plate, s3d.at(hex_tool, on=s3d.ring(HEX_COUNT, HEX_PATTERN_RADIUS)))
slot_tool = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), cut_height)
plate = s3d.cut(plate, s3d.at(slot_tool, on=s3d.grid(2, 1, SLOT_SPACING)))