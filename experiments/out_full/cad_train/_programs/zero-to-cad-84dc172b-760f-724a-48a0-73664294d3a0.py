import sand3d as s3d

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_THICKNESS = 5.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 2.0
SLOTS_PER_SIDE = 5
SLOT_SPACING = 6.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 20.0
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
RIB_THICKNESS = 3.0
RIB_SPACING = 12.0
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("base", s3d.rect(FRAME_WIDTH, FRAME_HEIGHT, chamfer=CHAMFER_DISTANCE), FRAME_THICKNESS)
horizontal = s3d.extrude("horizontal slot", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), FRAME_THICKNESS + BOSS_HEIGHT + RIB_THICKNESS)
horizontal_top = s3d.copy(horizontal)
horizontal_frames = s3d.grid(SLOTS_PER_SIDE, 1, (FRAME_WIDTH - 2 * SLOT_SPACING) / (SLOTS_PER_SIDE - 1))
s3d.cut(base, s3d.at(horizontal_top, z=(FRAME_THICKNESS - RIB_THICKNESS) / 2, on=horizontal_frames.move(y=FRAME_HEIGHT / 2 - SLOT_HEIGHT / 2)), s3d.at(horizontal, z=(FRAME_THICKNESS - RIB_THICKNESS) / 2, on=horizontal_frames.move(y=-(FRAME_HEIGHT / 2 - SLOT_HEIGHT / 2))))
vertical = s3d.extrude("vertical slot", s3d.rect(SLOT_HEIGHT, SLOT_WIDTH), FRAME_THICKNESS + BOSS_HEIGHT + RIB_THICKNESS)
vertical_right = s3d.copy(vertical)
vertical_frames = s3d.grid(1, SLOTS_PER_SIDE, 0, (FRAME_HEIGHT - 2 * SLOT_SPACING) / (SLOTS_PER_SIDE - 1))
s3d.cut(base, s3d.at(vertical_right, z=(FRAME_THICKNESS - RIB_THICKNESS) / 2, on=vertical_frames.move(x=FRAME_WIDTH / 2 - SLOT_WIDTH / 2)), s3d.at(vertical, z=(FRAME_THICKNESS - RIB_THICKNESS) / 2, on=vertical_frames.move(x=-(FRAME_WIDTH / 2 - SLOT_WIDTH / 2))))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
s3d.join(base, boss)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-MOUNT_HOLE_SPACING / 2, 0), (MOUNT_HOLE_SPACING / 2, 0)])
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=-RIB_THICKNESS)
rib_frames = s3d.grid(1, 4, 0, RIB_SPACING)
s3d.join(base, s3d.at(rib, on=rib_frames))