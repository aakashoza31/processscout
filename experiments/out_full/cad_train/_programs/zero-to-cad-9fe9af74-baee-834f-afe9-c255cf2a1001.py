import sand3d as s3d

CLIP_LENGTH = 70.0
CLIP_WIDTH = 30.0
SHEET_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 8.0
RIB_OFFSET_FROM_CENTER = 12.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 40.0
OUTER_CHAMFER = 0.6

clip = s3d.extrude("clip", s3d.rect(CLIP_LENGTH, CLIP_WIDTH, chamfer=OUTER_CHAMFER), SHEET_THICKNESS)
rib_center_y = -CLIP_WIDTH / 2 + RIB_OFFSET_FROM_CENTER
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), SHEET_THICKNESS), y=rib_center_y)
s3d.join(clip, rib)
s3d.cut(clip, s3d.at(s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_DEPTH, chamfer=OUTER_CHAMFER), SHEET_THICKNESS + 2 * OUTER_CHAMFER), z=-OUTER_CHAMFER))
s3d.hole(clip, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))