import sand3d as s3d

LEG_LENGTH_A = 60
LEG_LENGTH_B = 40
THICKNESS = 10
GUSSET_HEIGHT = 30
FILLET_RADIUS = 2
CHAMFER_DIST = 1
SLOT_WIDTH = 6
SLOT_LENGTH = 20
SLOT_DEPTH = 8
SLOT_OFFSET = 15

base = s3d.extrude("Base", s3d.poly([(0, 0), (LEG_LENGTH_A, 0), (LEG_LENGTH_A, THICKNESS), (THICKNESS, THICKNESS), (THICKNESS, LEG_LENGTH_B), (0, LEG_LENGTH_B)]), THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="all")
gusset = s3d.extrude("Gusset", s3d.poly([(THICKNESS, THICKNESS), (THICKNESS + GUSSET_HEIGHT, THICKNESS), (THICKNESS, THICKNESS + GUSSET_HEIGHT)]), THICKNESS)
s3d.chamfer(gusset, CHAMFER_DIST, edges="all")
s3d.join(base, gusset)
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH + (THICKNESS - SLOT_DEPTH))
slots = s3d.at(slots, x=LEG_LENGTH_A - SLOT_OFFSET - SLOT_LENGTH / 2, y=THICKNESS / 2, z=THICKNESS - SLOT_DEPTH)
slots2 = s3d.at(s3d.copy(slots), x=LEG_LENGTH_A - 2 * SLOT_OFFSET - SLOT_LENGTH / 2, y=THICKNESS / 2)
s3d.cut(base, slots, slots2)
s3d.transform(base, x=-LEG_LENGTH_A / 2, y=-LEG_LENGTH_B / 2)