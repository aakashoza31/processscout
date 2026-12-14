import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
THICKNESS = 12.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 8.0
SHOULDER_RADIUS = 4.0
CHAMFER_DIST = 1.0
MARGIN = 5.0

cross = s3d.extrude("Cross", s3d.poly([(-ARM_WIDTH/2,-ARM_LENGTH/2),(ARM_WIDTH/2,-ARM_LENGTH/2),(ARM_WIDTH/2,-ARM_WIDTH/2),(ARM_LENGTH/2,-ARM_WIDTH/2),(ARM_LENGTH/2,ARM_WIDTH/2),(ARM_WIDTH/2,ARM_WIDTH/2),(ARM_WIDTH/2,ARM_LENGTH/2),(-ARM_WIDTH/2,ARM_LENGTH/2),(-ARM_WIDTH/2,ARM_WIDTH/2),(-ARM_LENGTH/2,ARM_WIDTH/2),(-ARM_LENGTH/2,-ARM_WIDTH/2),(-ARM_WIDTH/2,-ARM_WIDTH/2)], chamfer=CHAMFER_DIST), THICKNESS)
s3d.hole(cross, SHOULDER_RADIUS * 2, depth=THICKNESS / 2)
slot_offset = ARM_LENGTH / 2 - SLOT_LENGTH / 2 - MARGIN
s3d.pocket(cross, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=cross.face("top").move(y=slot_offset))
s3d.pocket(cross, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=cross.face("top").move(y=-slot_offset))
s3d.pocket(cross, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=cross.face("top").move(x=slot_offset))
s3d.pocket(cross, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=cross.face("top").move(x=-slot_offset))