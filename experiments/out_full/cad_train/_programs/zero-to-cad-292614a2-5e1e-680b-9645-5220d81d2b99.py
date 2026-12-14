import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 40.0
BASE_HEIGHT = 5.0
BASE_CORNER_RADIUS = 4.0
CLIP_WIDTH = 30.0
CLIP_WALL_THICKNESS = 3.0
CLIP_HEIGHT = 20.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 5.0
RIB_DEPTH = 1.5
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 12.0
SLOT_DEPTH = 4.0
CHAMFER_SIZE = 2.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_HEIGHT)
s3d.at(base, y=-2.25)
clip_bottom = BASE_HEIGHT - 0.01
clip_center_z = clip_bottom + CLIP_HEIGHT / 2
clip = s3d.extrude("clip", s3d.poly([
    (-CLIP_WIDTH / 2, -CLIP_WALL_THICKNESS / 2),
    (CLIP_WIDTH / 2, -CLIP_WALL_THICKNESS / 2),
    (CLIP_WIDTH / 2, CLIP_WALL_THICKNESS / 2 - CHAMFER_SIZE),
    (CLIP_WIDTH / 2 - CHAMFER_SIZE, CLIP_WALL_THICKNESS / 2),
    (-CLIP_WIDTH / 2 + CHAMFER_SIZE, CLIP_WALL_THICKNESS / 2),
    (-CLIP_WIDTH / 2, CLIP_WALL_THICKNESS / 2 - CHAMFER_SIZE),
]), CLIP_HEIGHT)
s3d.at(clip, y=BASE_DEPTH / 2 + CLIP_WALL_THICKNESS / 2 - 2.25, z=clip_bottom)
assembly = s3d.join(base, clip)

rib_count = int((CLIP_HEIGHT - 4.0) // RIB_SPACING) + 1
rib_start_z = clip_center_z - (rib_count - 1) * RIB_SPACING / 2

def rib(z):
    return s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), y=BASE_DEPTH / 2 + CLIP_WALL_THICKNESS + RIB_DEPTH / 2 - 2.25, z=z - RIB_HEIGHT / 2)

for index in range(rib_count):
    assembly = s3d.join(assembly, rib(rib_start_z + index * RIB_SPACING))
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH + CLIP_WALL_THICKNESS, SLOT_HEIGHT), y=BASE_DEPTH / 2 + CLIP_WALL_THICKNESS - SLOT_DEPTH / 2 - 2.25, z=clip_center_z - SLOT_HEIGHT / 2)
s3d.cut(assembly, slot)