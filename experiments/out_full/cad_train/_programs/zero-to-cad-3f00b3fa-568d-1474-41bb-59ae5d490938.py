import sand3d as s3d
OUTER_DIAMETER = 40
BODY_LENGTH = 80
WALL_THICKNESS = 5
FLANGE_LENGTH = 12
SLOT_WIDTH = 8
SLOT_LENGTH = 60
PINHOLE_DIAMETER = 5
CHAMFER_SIZE = 1
MOUNT_HOLE_DIAMETER = 6
MOUNT_HOLE_SPACING = 30
BOSS_DIAMETER = 20
BOSS_HEIGHT = 5
body = s3d.cylinder("Valve body", OUTER_DIAMETER, BODY_LENGTH)
inner = s3d.at(s3d.cylinder("Inner cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, inner)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
slot = s3d.at(s3d.box("Long slot", SLOT_WIDTH, SLOT_LENGTH, BODY_LENGTH + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(body, slot)
side_holes = s3d.ring(2, MOUNT_HOLE_SPACING / 2, start=90, angle=180, on=s3d.Frame((0, 0, BODY_LENGTH / 2), normal=(1, 0, 0), up=(0, 1, 0)))
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=OUTER_DIAMETER + 2 * WALL_THICKNESS, on=side_holes)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BODY_LENGTH - BOSS_HEIGHT)
s3d.join(body, boss)