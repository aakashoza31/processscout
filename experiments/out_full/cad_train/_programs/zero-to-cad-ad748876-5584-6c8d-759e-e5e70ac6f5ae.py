import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_HEIGHT = 15.0
WALL_THICKNESS = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
BOSS_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_SPACING_X = 60.0
MOUNT_SPACING_Y = 40.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 8.0
SLOT_SPACING = 12.0

cover = s3d.extrude("cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, chamfer=CHAMFER_SIZE), COVER_HEIGHT)
cavity = s3d.at(s3d.extrude("interior cavity", s3d.rect(COVER_LENGTH - 2 * WALL_THICKNESS, COVER_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), COVER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cover, cavity)
s3d.hole(cover, MOUNT_HOLE_DIAMETER, depth=COVER_HEIGHT, on=s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Y))
slot_depth = COVER_HEIGHT - WALL_THICKNESS
right_frames = s3d.grid(1, 3, 0, SLOT_SPACING).move(x=COVER_LENGTH / 2 - slot_depth / 2, z=COVER_HEIGHT / 2)
left_frames = s3d.grid(1, 3, 0, SLOT_SPACING).move(x=-COVER_LENGTH / 2 + slot_depth / 2, z=COVER_HEIGHT / 2)
right_slots = s3d.at(s3d.box("right side slot", slot_depth, SLOT_WIDTH, SLOT_HEIGHT), on=right_frames)
left_slots = s3d.at(s3d.box("left side slot", slot_depth, SLOT_WIDTH, SLOT_HEIGHT), on=left_frames)
s3d.cut(cover, right_slots, left_slots)
s3d.hole(cover, BOSS_DIAMETER, depth=BOSS_HEIGHT + WALL_THICKNESS, on=cover.face("top"))
s3d.hole(cover, BOSS_HOLE_DIAMETER, depth=COVER_HEIGHT, on=(0, 0))