import sand3d as s3d

COVER_WIDTH = 80.0
COVER_DEPTH = 60.0
COVER_HEIGHT = 12.0
WALL_THICKNESS = 2.5
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0
CENTRAL_HOLE_DIAMETER = 25.0
CLIP_EXTENSION = 10.0
CLIP_THICKNESS = 1.5
CLIP_TAB_HEIGHT = 4.0
CLIP_TAB_COUNT = 4
CLIP_TAB_SPACING = 2.0

cover = s3d.extrude("Cover", s3d.rect(COVER_WIDTH, COVER_DEPTH, r=FILLET_RADIUS), COVER_HEIGHT)
s3d.hole(cover, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
s3d.hole(cover, CENTRAL_HOLE_DIAMETER)
clip = s3d.at(s3d.box("Clip", CLIP_EXTENSION, CLIP_THICKNESS, COVER_HEIGHT), y=-COVER_DEPTH / 2 - CLIP_THICKNESS / 2)
s3d.join(cover, clip)
slot_gap = (COVER_HEIGHT - (CLIP_TAB_COUNT * CLIP_TAB_HEIGHT) - ((CLIP_TAB_COUNT + 1) * CLIP_TAB_SPACING)) / (CLIP_TAB_COUNT + 1)
slot_height = abs(slot_gap)
slot_depth = CLIP_THICKNESS + WALL_THICKNESS
slot_cutter = s3d.box("Slot cutter", CLIP_EXTENSION, slot_depth, slot_height)
slot_centers = [-4.8, -1.6, 1.6, 4.8]
for z in slot_centers:
    tool = s3d.at(s3d.copy(slot_cutter), y=COVER_DEPTH / 2 - slot_depth / 2, z=COVER_HEIGHT / 2 + z - slot_height / 2)
    s3d.cut(cover, tool)
s3d.delete(slot_cutter)