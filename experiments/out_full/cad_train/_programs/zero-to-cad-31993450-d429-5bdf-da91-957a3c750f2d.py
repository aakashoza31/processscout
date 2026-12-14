import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
WALL_THICKNESS = 2.0
GAP_BETWEEN_WALLS = 2.0
END_BRIDGE_LENGTH = 8.0
OUTER_FILLET_RADIUS = 4.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 10.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 4.0

base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
channel_length = BRACKET_LENGTH - 2 * END_BRIDGE_LENGTH
channel_depth = BRACKET_THICKNESS + 1.0
channel = s3d.box("channel tool", channel_length, GAP_BETWEEN_WALLS, channel_depth)
s3d.cut(base, channel)
rib = s3d.box("rib", channel_length, RIB_WIDTH, RIB_HEIGHT)
s3d.join(base, rib)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, MOUNT_HOLE_DIA, on=[s3d.Frame((-MOUNT_HOLE_SPACING / 2, 0, 0)), s3d.Frame((MOUNT_HOLE_SPACING / 2, 0, 0))])