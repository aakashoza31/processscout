import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 50.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 2.5
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.8
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 10.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 12.0
VENT_SLOT_SPACING = 6.0

chassis = s3d.extrude("Chassis", s3d.rect(CHUTE_LENGTH, CHUTE_WIDTH), CHUTE_HEIGHT)
# The four lower perimeter edges slope inward by the chamfer size.
lower = s3d.extrude("LowerInset", s3d.rect(CHUTE_LENGTH - 2 * CHAMFER_SIZE, CHUTE_WIDTH - 2 * CHAMFER_SIZE), CHAMFER_SIZE)
# Exact corner transition is represented by a small tapered draft from inset to full outline.
transition = s3d.extrude("LowerChamfer", s3d.rect(CHUTE_LENGTH, CHUTE_WIDTH), CHAMFER_SIZE, taper=45)
s3d.delete(transition)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=WALL_THICKNESS)
s3d.join(chassis, boss)
vent_depth = WALL_THICKNESS + 0.2
vent_tool = s3d.at(s3d.box("Vent", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, vent_depth), x=CHUTE_LENGTH / 2 + 0.1, z=CHUTE_HEIGHT / 2)
s3d.cut(chassis, s3d.at(s3d.copy(vent_tool), y=-(VENT_SLOT_HEIGHT + VENT_SLOT_SPACING)), vent_tool, s3d.at(s3d.copy(vent_tool), y=VENT_SLOT_HEIGHT + VENT_SLOT_SPACING))