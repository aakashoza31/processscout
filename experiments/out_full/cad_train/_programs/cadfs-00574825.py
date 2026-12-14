import sand3d as s3d

HALF_WIDTH = 5.0
SHOULDER_HEIGHT = 6.5
BAR_LENGTH = 45.0
BOSS_RADIUS = 3.0
BORE_RADIUS = 1.5
BOSS_EXTENSION = 5.0
BOSS_CHAMFER = 1.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 6.0
SLOT_OFFSET_FROM_END = 5.0

bar = s3d.extrude("bar", s3d.poly([(-HALF_WIDTH, SHOULDER_HEIGHT), (HALF_WIDTH, SHOULDER_HEIGHT), (HALF_WIDTH, 0), s3d.arc(center=(0, 0), r=HALF_WIDTH, start=0, end=-180), (-HALF_WIDTH, SHOULDER_HEIGHT)]), BAR_LENGTH)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BAR_LENGTH + 2 * BOSS_EXTENSION), z=-BOSS_EXTENSION)
bar = s3d.join(bar, boss)
s3d.chamfer(bar, BOSS_CHAMFER, angle=35)
s3d.hole(bar, 2 * BORE_RADIUS, depth=BAR_LENGTH + 2 * BOSS_EXTENSION, on=s3d.Frame((0, 0, -BOSS_EXTENSION)))
slots = s3d.box("slot", SLOT_WIDTH, SHOULDER_HEIGHT + 2, SLOT_LENGTH)
slots = s3d.at(slots, y=3.25, z=SLOT_OFFSET_FROM_END)
far_slot = s3d.at(s3d.copy(slots), z=BAR_LENGTH - SLOT_OFFSET_FROM_END - SLOT_LENGTH)
s3d.cut(bar, slots, far_slot)