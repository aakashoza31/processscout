import sand3d as s3d
OUTER_DIA = 80.0
BEARING_DIA = 30.0
BLOCK_LEN = 70.0
BEARING_LEN = 30.0
SHOULDER_ADD = 5.0
SHOULDER_LEN = 10.0
PIN_DIA = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 50.0
RELIEF_EXTRA = 2.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 5.0
body = s3d.cylinder("Body", OUTER_DIA, BLOCK_LEN)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), y=BLOCK_LEN / 2)
s3d.join(body, boss)
s3d.hole(body, MOUNT_HOLE_DIA, depth=BLOCK_LEN, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))
bearing_offset = (BLOCK_LEN - BEARING_LEN) / 2
bottom = s3d.Frame((0, bearing_offset, 0), normal=(0, 0, -1))
s3d.hole(body, BEARING_DIA, depth=BEARING_LEN, on=bottom)
relief_depth = BEARING_LEN / 2
s3d.hole(body, BEARING_DIA + RELIEF_EXTRA * 2, depth=relief_depth, on=s3d.Frame((0, bearing_offset + BEARING_LEN / 2, 0), normal=(0, 0, -1)))
shoulder_offset = bearing_offset + BEARING_LEN - SHOULDER_LEN
s3d.hole(body, BEARING_DIA + SHOULDER_ADD * 2, depth=SHOULDER_LEN, on=s3d.Frame((0, shoulder_offset, 0), normal=(0, 0, -1)))