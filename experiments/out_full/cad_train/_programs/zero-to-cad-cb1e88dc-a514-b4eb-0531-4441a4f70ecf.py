import sand3d as s3d

ARM_LENGTH = 40.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
HOLE_DIA = 12.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
CHAMFER_SIZE = 1.5
POCKET_WIDTH = 6.0
POCKET_DEPTH = 3.0

h = ARM_WIDTH / 2
l = ARM_LENGTH
c = CHAMFER_SIZE
outline = [(-h+c,l), (h-c,l), (h,l-c), (h,h+c), (h+c,h), (l-c,h), (l,h-c), (l,-h+c), (l-c,-h), (h+c,-h), (h,-h-c), (h,-l+c), (h-c,-l), (-h+c,-l), (-h,-l+c), (-h,-h-c), (-h-c,-h), (-l+c,-h), (-l,-h+c), (-l,h-c), (-l+c,h), (-h-c,h), (-h,h+c), (-h,l-c)]
base = s3d.extrude("CrossArm", s3d.poly(outline), THICKNESS)
s3d.hole(base, HOLE_DIA)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS * 3, both=True)
s3d.cut(base, s3d.at(s3d.copy(slot), z=THICKNESS / 2, rz=45), s3d.at(slot, z=THICKNESS / 2, rz=-45))
pocket_tool = s3d.extrude("pocket cutter", s3d.rect(POCKET_WIDTH, POCKET_WIDTH), POCKET_DEPTH)
s3d.cut(base, s3d.at(s3d.copy(pocket_tool), x=ARM_LENGTH/2, z=THICKNESS-POCKET_DEPTH), s3d.at(s3d.copy(pocket_tool), x=-ARM_LENGTH/2, z=THICKNESS-POCKET_DEPTH), s3d.at(s3d.copy(pocket_tool), y=ARM_LENGTH/2, z=THICKNESS-POCKET_DEPTH), s3d.at(pocket_tool, y=-ARM_LENGTH/2, z=THICKNESS-POCKET_DEPTH))