import sand3d as s3d

CLIP_LENGTH = 80.0
CLIP_HEIGHT = 20.0
CLIP_THICKNESS = 6.0
OUTER_FILLET = 0.6
SLOT_WIDTH = 4.0
SLOT_LENGTH = 60.0
THROUGH_HOLE_DIA = 5.0
ENTRY_CHAMFER = 1.5
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0

clip = s3d.box("Clip", CLIP_LENGTH, CLIP_HEIGHT, CLIP_THICKNESS)
slot = s3d.box("Slot", CLIP_LENGTH + 2 * ENTRY_CHAMFER, SLOT_LENGTH, SLOT_WIDTH)
s3d.transform(slot, z=(CLIP_THICKNESS - SLOT_WIDTH) / 2)
s3d.cut(clip, slot)
rib_cutters = s3d.at(s3d.box("Rib cutout", RIB_WIDTH, RIB_HEIGHT, CLIP_THICKNESS + 2 * OUTER_FILLET), on=s3d.grid(5, 1, RIB_SPACING).move(x=-10, y=-CLIP_HEIGHT / 2 + RIB_HEIGHT / 2), z=-OUTER_FILLET)
s3d.cut(clip, rib_cutters)
s3d.hole(clip, THROUGH_HOLE_DIA, on=s3d.Frame((0, 0, CLIP_THICKNESS / 2), (1, 0, 0)))
