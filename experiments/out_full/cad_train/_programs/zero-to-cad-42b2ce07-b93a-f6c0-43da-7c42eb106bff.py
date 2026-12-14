import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
RIB_WIDTH = 3
RIB_HEIGHT = 4
SLOT_COUNT = 8
SLOT_LENGTH = 20
SLOT_WIDTH = 5
SLOT_DEPTH = PLATE_THICKNESS - 0.8
BOSS_DIAMETER = 15
BOSS_HEIGHT = 8
HOLE_DIAMETER = 5
HOLE_EDGE_MARGIN = 10
CHAMFER_DISTANCE = 0.5
RIB_OVERLAP = 1

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)

rib = s3d.extrude("RibOuter", s3d.rect(PLATE_LENGTH + 2 * RIB_WIDTH, PLATE_WIDTH + 2 * RIB_WIDTH, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS - RIB_OVERLAP)
rib = s3d.cut(rib, s3d.at(s3d.box("RibInner", PLATE_LENGTH, PLATE_WIDTH, RIB_HEIGHT + PLATE_THICKNESS), z=PLATE_THICKNESS - RIB_OVERLAP - PLATE_THICKNESS / 2))
s3d.join(plate, rib)

s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_EDGE_MARGIN, PLATE_WIDTH - 2 * HOLE_EDGE_MARGIN))
slot_radius = PLATE_LENGTH / 2 - RIB_WIDTH - SLOT_LENGTH / 2
slot_tool = s3d.box("SlotCutter", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH)
slot_tool = s3d.at(slot_tool, z=PLATE_THICKNESS - SLOT_DEPTH)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, slot_radius)))