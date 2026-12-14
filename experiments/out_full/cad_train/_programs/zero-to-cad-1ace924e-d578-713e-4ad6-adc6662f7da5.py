import sand3d as s3d
LEAF_LENGTH = 80
LEAF_WIDTH = 30
LEAF_THICKNESS = 5
POCKET_LENGTH = 40
POCKET_WIDTH = 20
CLEARANCE_HOLE_DIA = 8
CHAMFER_SIZE = 1
NOTCH_LENGTH = 12
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_SPACING = 20
RIB_HEIGHT = 2
RIB_WIDTH = LEAF_WIDTH - 6
NOTCH_OFFSET = (LEAF_LENGTH - NOTCH_LENGTH) / 2

plate = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
notch = s3d.extrude("Notch tool", s3d.rect(NOTCH_LENGTH, LEAF_WIDTH + 2), LEAF_THICKNESS + 2)
notch = s3d.at(notch, z=-1)
s3d.cut(plate, s3d.at(s3d.copy(notch), x=-NOTCH_OFFSET), s3d.at(notch, x=NOTCH_OFFSET))
pocket = s3d.extrude("Pocket tool", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), LEAF_THICKNESS + 2)
pocket = s3d.at(pocket, z=-1)
s3d.cut(plate, pocket)
rib = s3d.box("Rib", RIB_WIDTH, LEAF_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(plate, rib)
s3d.hole(plate, CLEARANCE_HOLE_DIA)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")