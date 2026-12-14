import sand3d as s3d

JAW_LENGTH = 80
JAW_HEIGHT = 30
PROFILE_THICKNESS = 15
TIP_LENGTH = 60
TIP_HEIGHT = 20
SLOT_WIDTH = 6
SLOT_LENGTH = 40
BOSS_RADIUS = 8
BOSS_HEIGHT = 12
MOUNT_HOLE_DIA = 5
MOUNT_SPACING = 50
CHAMFER_DIST = 1.5

body = s3d.loft("Jaw",
    s3d.at(s3d.rect(JAW_LENGTH, JAW_HEIGHT), z=0),
    s3d.at(s3d.rect(TIP_LENGTH, TIP_HEIGHT), z=PROFILE_THICKNESS))
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=CHAMFER_DIST), PROFILE_THICKNESS * 3, both=True)
s3d.cut(body, s3d.at(slot, z=PROFILE_THICKNESS / 2))
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING))