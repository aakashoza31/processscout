import sand3d as s3d

SCALE = 25.4
THICKNESS_IN = 0.2
THICKNESS = THICKNESS_IN * SCALE
CHAMFER_IN = 0.075
CHAMFER = CHAMFER_IN * SCALE
SHAFT_DIA_IN = 0.5
SHAFT_DIA = SHAFT_DIA_IN * SCALE
INNER_RADIUS = SHAFT_DIA / 2
WALL_THK_IN = 0.1
WALL_THK = WALL_THK_IN * SCALE
OUTER_RADIUS = INNER_RADIUS + WALL_THK
SLOT_WIDTH = 1.0
SLOT_DEPTH = 0.8 * THICKNESS
SLOT_COUNT = 6
TAB_WIDTH = 8.0
TAB_HEIGHT = 3.0
TAB_DEPTH = 0.6 * THICKNESS
HOLE_DIA = 1.0
RIB_SIZE = 2.0
RIB_HEIGHT = 0.4 * THICKNESS

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, THICKNESS)
s3d.chamfer(part, CHAMFER, edges="top bottom")
s3d.hole(part, SHAFT_DIA)

slot = s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH + CHAMFER)
slot = s3d.at(slot, z=THICKNESS - SLOT_DEPTH / 2 - (SLOT_DEPTH + CHAMFER) / 2)
s3d.cut(part, s3d.at(slot, on=s3d.ring(SLOT_COUNT, INNER_RADIUS + WALL_THK / 2)))

tab = s3d.box("Tab recess cutter", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH + CHAMFER)
tab = s3d.at(tab, y=OUTER_RADIUS / 2, z=THICKNESS - TAB_DEPTH / 2 - (TAB_DEPTH + CHAMFER) / 2)
s3d.cut(part, tab)

holes = s3d.cylinder("Hole cutter", HOLE_DIA, THICKNESS + 2 * CHAMFER)
holes = s3d.at(holes, z=THICKNESS / 2)
s3d.cut(part, s3d.at(holes, on=s3d.ring(4, (INNER_RADIUS + OUTER_RADIUS) / 2, start=45)))

rib = s3d.extrude("Rib", s3d.polygon(3, RIB_SIZE), RIB_HEIGHT)
rib = s3d.at(rib, y=INNER_RADIUS / 2, z=THICKNESS, rz=90)
s3d.join(part, rib)