import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 3.0
CLIP_WALL_THICKNESS = 2.0
CLIP_LEG_HEIGHT = 10.0
CLIP_LEG_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET_Y = 10.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 2.0

base = s3d.box("base", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
clip_origin_y = -PLATE_HEIGHT / 2 + CLIP_LEG_LENGTH / 2
clip = s3d.extrude("clip", s3d.poly([(0, clip_origin_y), (CLIP_LEG_LENGTH, clip_origin_y), (CLIP_LEG_LENGTH, clip_origin_y + CLIP_WALL_THICKNESS), (CLIP_WALL_THICKNESS, clip_origin_y + CLIP_WALL_THICKNESS), (CLIP_WALL_THICKNESS, clip_origin_y + CLIP_LEG_HEIGHT), (0, clip_origin_y + CLIP_LEG_HEIGHT)]), PLATE_THICKNESS, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
rib_center_y = PLATE_HEIGHT / 2 - RIB_WIDTH / 2
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), y=rib_center_y, z=PLATE_THICKNESS)
s3d.join(base, clip, rib)
slot_center_x = CLIP_WALL_THICKNESS - SLOT_WIDTH / 2
slot_center_y = clip_origin_y
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS + PLATE_THICKNESS), x=slot_center_x, y=slot_center_y)
s3d.cut(base, slot)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(0, MOUNT_HOLE_OFFSET_Y)], depth=None)