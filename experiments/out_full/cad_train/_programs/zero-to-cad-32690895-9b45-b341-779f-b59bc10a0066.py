import sand3d as s3d

BODY_DIAMETER = 40.0
BODY_LENGTH = 70.0
WALL_THICKNESS = 4.0
FLANGE_THICKNESS = 8.0
FLANGE_DIAMETER = 70.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
GAUGE_HOLE_DIAMETER = 8.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 40.0
PORT_DIAMETER = 12.0
CHAMFER = 1.0

body = s3d.cylinder("Body", BODY_DIAMETER, BODY_LENGTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_DIAMETER, FLANGE_THICKNESS), z=BODY_LENGTH)
s3d.join(body, flange)
boss_straight_height = BOSS_HEIGHT - CHAMFER
boss_straight = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, boss_straight_height), z=BODY_LENGTH + FLANGE_THICKNESS)
boss_top = s3d.at(s3d.cone("Boss top chamfer", BOSS_DIAMETER, CHAMFER, d2=BOSS_DIAMETER - 2 * CHAMFER), z=BODY_LENGTH + FLANGE_THICKNESS + boss_straight_height)
s3d.join(body, boss_straight, boss_top)
s3d.hole(body, GAUGE_HOLE_DIAMETER, depth=BOSS_HEIGHT - CHAMFER, csk=(GAUGE_HOLE_DIAMETER + 2 * CHAMFER, 90), on=s3d.Frame((0, 0, BODY_LENGTH + FLANGE_THICKNESS + BOSS_HEIGHT)))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, FLANGE_DIAMETER / 2 - WALL_THICKNESS - MOUNT_HOLE_DIAMETER / 2).move(z=BODY_LENGTH + FLANGE_THICKNESS))
port_length = FLANGE_DIAMETER + 2 * BODY_DIAMETER
port_tool = s3d.at(s3d.cylinder("Side port tool", PORT_DIAMETER, port_length), y=port_length / 2, rx=90)
s3d.cut(body, s3d.at(s3d.copy(port_tool), z=BODY_LENGTH / 2), s3d.at(port_tool, z=BODY_LENGTH / 3))
s3d.hole(body, BODY_DIAMETER - 2 * WALL_THICKNESS, depth=BODY_LENGTH + 2 * CHAMFER, on=s3d.Frame((0, 0, BODY_LENGTH)))