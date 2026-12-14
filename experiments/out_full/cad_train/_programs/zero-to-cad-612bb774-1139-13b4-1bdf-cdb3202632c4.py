import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_HEIGHT = 12.0
POCKET_DEPTH = 2.0
INNER_MARGIN = 5.0
WALL_THICKNESS = 1.0
CHAMFER_DISTANCE = 0.5
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 15.0
BOSS_SPACING_X = 20.0
BOSS_SPACING_Y = 20.0
BOSS_MARGIN = 10.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 5.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
cavity_length = BASE_LENGTH - 2 * INNER_MARGIN - 2 * WALL_THICKNESS
cavity_width = BASE_WIDTH - 2 * INNER_MARGIN - 2 * WALL_THICKNESS
s3d.pocket(base, s3d.rect(cavity_length, cavity_width), depth=POCKET_DEPTH + WALL_THICKNESS, on=base.face("bottom"))
boss_frames = s3d.grid(3, 2, BOSS_SPACING_X, BOSS_SPACING_Y).offset(BASE_HEIGHT)
bosses = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), on=boss_frames)
s3d.join(base, bosses)
x_frames = s3d.grid(2, 2, MOUNT_HOLE_OFFSET * 2, MOUNT_HOLE_OFFSET * 2, on=s3d.Frame((-BASE_LENGTH / 2, 0, BASE_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=x_frames)
y_frames = s3d.grid(2, 2, MOUNT_HOLE_OFFSET * 2, MOUNT_HOLE_OFFSET * 2, on=s3d.Frame((0, -BASE_WIDTH / 2, BASE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=y_frames)
