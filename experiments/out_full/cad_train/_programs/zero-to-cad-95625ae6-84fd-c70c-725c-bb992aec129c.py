import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_HEIGHT = 15.0
WALL_THICKNESS = 3.0
BOSS_DIAMETER = 25.0
BOSS_HEIGHT = 20.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = WALL_THICKNESS + 0.5
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 0.8
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_OFFSET = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = WALL_THICKNESS
RIB_SPACING = BASE_WIDTH / 3

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE, angle=45)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(base, boss)

slot_cutter_depth = SLOT_DEPTH + WALL_THICKNESS
slot_spacing = (BASE_HEIGHT - SLOT_LENGTH) / 2
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), slot_cutter_depth)
slot_frames = [s3d.Frame((BASE_LENGTH / 2 - SLOT_DEPTH, 0, slot_spacing), (1, 0, 0), (0, 0, 1)), s3d.Frame((BASE_LENGTH / 2 - SLOT_DEPTH, 0, 0), (1, 0, 0), (0, 0, 1)), s3d.Frame((BASE_LENGTH / 2 - SLOT_DEPTH, 0, -slot_spacing), (1, 0, 0), (0, 0, 1))]
slot_tools = s3d.at(slot_tool, on=slot_frames)
s3d.cut(base, slot_tools)

s3d.hole(base, MOUNTING_HOLE_DIAMETER, depth=BASE_HEIGHT + BOSS_HEIGHT + WALL_THICKNESS, on=s3d.grid(2, 2, BASE_LENGTH - 2 * MOUNTING_OFFSET, BASE_WIDTH - 2 * MOUNTING_OFFSET))