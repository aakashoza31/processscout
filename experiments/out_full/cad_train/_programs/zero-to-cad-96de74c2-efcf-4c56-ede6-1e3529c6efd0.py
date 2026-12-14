import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_HEIGHT = 15.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 20.0
SHELL_THICKNESS = 2.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0

base = s3d.extrude("BaseShell", s3d.poly([(-BASE_LENGTH / 2, -BASE_WIDTH / 2), (BASE_LENGTH / 2, -BASE_WIDTH / 2), (BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_SIZE), (BASE_LENGTH / 2 - CHAMFER_SIZE, BASE_WIDTH / 2), (-BASE_LENGTH / 2 + CHAMFER_SIZE, BASE_WIDTH / 2), (-BASE_LENGTH / 2, BASE_WIDTH / 2 - CHAMFER_SIZE)]), BASE_HEIGHT)
cavity_length = BASE_LENGTH - 2 * SHELL_THICKNESS
cavity_width = BASE_WIDTH - 2 * SHELL_THICKNESS
cavity_chamfer = max(0.0, CHAMFER_SIZE - SHELL_THICKNESS)
cavity = s3d.at(s3d.extrude("Cavity", s3d.poly([(-cavity_length / 2, -cavity_width / 2), (cavity_length / 2, -cavity_width / 2), (cavity_length / 2, cavity_width / 2 - cavity_chamfer), (cavity_length / 2 - cavity_chamfer, cavity_width / 2), (-cavity_length / 2 + cavity_chamfer, cavity_width / 2), (-cavity_length / 2, cavity_width / 2 - cavity_chamfer)]), BASE_HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.cut(base, cavity)
s3d.join(base, boss)
hole_depth = BASE_HEIGHT + BOSS_HEIGHT
side_hole = s3d.at(s3d.cylinder("MountHoleTool", MOUNT_HOLE_DIAMETER, hole_depth + SHELL_THICKNESS), x=-BASE_LENGTH / 2, y=0, z=BASE_HEIGHT / 2, ry=90)
side_hole_other = s3d.at(s3d.cylinder("MountHoleToolOther", MOUNT_HOLE_DIAMETER, hole_depth + SHELL_THICKNESS), x=BASE_LENGTH / 2, y=0, z=BASE_HEIGHT / 2, ry=-90)
s3d.cut(base, side_hole, side_hole_other)