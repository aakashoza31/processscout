import sand3d as s3d

HEAD_RADIUS = 2.5
HEAD_THICKNESS = 1.0
HEAD_EDGE_RADIUS = 0.5
STEM_RADIUS = 1.0
STEM_LENGTH = 5.0
STEM_EDGE_RADIUS = 0.2
SLOT_WIDTH = 0.6
SLOT_LENGTH = 5.0
SLOT_DEPTH = 0.5

head = s3d.cylinder("Head", 2 * HEAD_RADIUS, HEAD_THICKNESS)
head = s3d.at(head, z=STEM_LENGTH)
s3d.fillet(head, HEAD_EDGE_RADIUS, edges="top bottom")
stem = s3d.cylinder("Stem", 2 * STEM_RADIUS, STEM_LENGTH)
s3d.fillet(stem, STEM_EDGE_RADIUS, edges="top bottom")
slot = s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH)
slot = s3d.at(slot, z=STEM_LENGTH + HEAD_THICKNESS - SLOT_DEPTH)
s3d.cut(head, slot)