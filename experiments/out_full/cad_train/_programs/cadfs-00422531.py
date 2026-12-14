import sand3d as s3d

HEIGHT = 152.4
OUTER_DIAMETER = 45.72
INNER_DIAMETER = 27.178
BOTTOM_THICKNESS = 20.32
SLOT_WIDTH = 5.08
SLOT_BOTTOM = 81.28
SLOT_TOP = 144.78
SLOT_HEIGHT = SLOT_TOP - SLOT_BOTTOM
SLOT_DEPTH = 50.8
SCALLOP_OFFSET = 9.8425
SCALLOP_DIAMETER = 9.525
SCALLOP_DEPTH = 16.51

body = s3d.cylinder("Turned shell", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("Inner cavity", INNER_DIAMETER, HEIGHT - BOTTOM_THICKNESS), z=BOTTOM_THICKNESS)
s3d.cut(body, cavity)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT), z=SLOT_BOTTOM)
s3d.cut(body, slot, s3d.transform(s3d.copy(slot), rz=90))
scallop = s3d.at(s3d.cylinder("Top scallop cutter", SCALLOP_DIAMETER, SCALLOP_DEPTH), z=HEIGHT - SCALLOP_DEPTH)
s3d.cut(body, s3d.at(s3d.copy(scallop), x=-SCALLOP_OFFSET), s3d.at(s3d.copy(scallop), y=-SCALLOP_OFFSET), s3d.at(s3d.copy(scallop), x=SCALLOP_OFFSET), s3d.at(scallop, y=SCALLOP_OFFSET))
s3d.chamfer(body, 2.54, edges="top bottom")