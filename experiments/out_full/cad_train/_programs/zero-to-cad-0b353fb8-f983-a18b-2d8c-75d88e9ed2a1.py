import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 5.0
BASE_CORNER_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 20.0
CLIP_THICKNESS = 4.0
CLIP_WIDTH = 15.0
CLIP_LENGTH = 40.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 12.0
TIP_CHAMFER = 1.0
WEB_THICKNESS = 1.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_HEIGHT)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))

half_length = CLIP_LENGTH / 2
half_thickness = CLIP_THICKNESS / 2
clip = s3d.extrude("Clip", s3d.poly([
    (-half_length, -half_thickness),
    (half_length - TIP_CHAMFER, -half_thickness),
    (half_length, -half_thickness + TIP_CHAMFER),
    (half_length, half_thickness - TIP_CHAMFER),
    (half_length - TIP_CHAMFER, half_thickness),
    (-half_length, half_thickness),
]), CLIP_WIDTH)
slot = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), CLIP_WIDTH + BASE_HEIGHT + CLIP_WIDTH), x=(CLIP_LENGTH - TIP_CHAMFER) / 2, y=CLIP_THICKNESS / 2, z=-(BASE_HEIGHT + CLIP_WIDTH) / 2)
s3d.cut(clip, slot)
web = s3d.at(s3d.box("Web", CLIP_LENGTH - TIP_CHAMFER, WEB_THICKNESS, CLIP_WIDTH), y=CLIP_THICKNESS / 2 - WEB_THICKNESS / 2)
s3d.join(clip, web)
clip = s3d.at(clip, x=-(BASE_WIDTH / 2) + CLIP_LENGTH / 2 + 2, z=BASE_HEIGHT)
s3d.join(base, clip)