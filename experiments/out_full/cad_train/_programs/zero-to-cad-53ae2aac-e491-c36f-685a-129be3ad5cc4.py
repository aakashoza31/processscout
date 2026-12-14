import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
CORNER_RADIUS = 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 4.5
CHAMFER_DIST = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_LENGTH = 40.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_OFFSET_Y = -ARM_WIDTH / 2 + SLOT_WIDTH / 2 + 5.0

base = s3d.extrude("Base", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_DIST), ARM_THICKNESS)
corner_x = ARM_LENGTH / 2 - CORNER_RADIUS
corner_y = ARM_WIDTH / 2 - CORNER_RADIUS
corner_tool = s3d.at(s3d.cylinder("CornerCut", CORNER_RADIUS * 2, ARM_THICKNESS + 2.0), x=corner_x, y=corner_y, z=-1.0)
s3d.cut(base, corner_tool)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(base, boss)
pattern_radius = BOSS_RADIUS + 10.0
hole_tools = s3d.at(s3d.cylinder("ThroughHoleTool", HOLE_DIAMETER, ARM_THICKNESS + BOSS_HEIGHT + 2.0), on=s3d.ring(4, pattern_radius), z=-2.0)
s3d.cut(base, hole_tools)
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), x=-ARM_LENGTH / 4)
s3d.join(base, rib)
slot_tool = s3d.at(s3d.box("Slot", SLOT_LENGTH, SLOT_WIDTH, ARM_THICKNESS + 2.0), y=SLOT_OFFSET_Y, z=-1.0)
s3d.cut(base, slot_tool)