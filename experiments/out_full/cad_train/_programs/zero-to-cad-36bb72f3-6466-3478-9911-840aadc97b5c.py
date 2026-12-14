import sand3d as s3d

FIN_LENGTH = 80.0
FIN_WIDTH = 40.0
FIN_THICKNESS = 5.0
RIB_WIDTH = 30.0
RIB_LENGTH = 50.0
RIB_THICKNESS = 3.0
SLOT_WIDTH = 6.0
SLOT_MARGIN = 5.0
CHAMFER_DIST = 0.3
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
SPLIT_GAP = 0.5

base = s3d.box("Fin", FIN_WIDTH, FIN_LENGTH, FIN_THICKNESS)
rib = s3d.at(s3d.box("Central rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=FIN_THICKNESS)
fin = s3d.join(base, rib)
slot_length = FIN_LENGTH - 2 * SLOT_MARGIN
side_slots = s3d.at(s3d.box("Side slot", SLOT_WIDTH, slot_length, FIN_THICKNESS + RIB_THICKNESS + 2.0), x=-(FIN_WIDTH / 2 - SLOT_MARGIN - SLOT_WIDTH / 2), z=-1.0)
other_slot = s3d.at(s3d.copy(side_slots), x=FIN_WIDTH / 2 - SLOT_MARGIN - SLOT_WIDTH / 2)
center_slot = s3d.box("Central split", SPLIT_GAP, slot_length, FIN_THICKNESS + RIB_THICKNESS + 2.0)
center_slot = s3d.at(center_slot, z=-1.0)
s3d.cut(fin, side_slots, other_slot, center_slot)
s3d.hole(fin, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)])
s3d.chamfer(fin, CHAMFER_DIST, edges="top")