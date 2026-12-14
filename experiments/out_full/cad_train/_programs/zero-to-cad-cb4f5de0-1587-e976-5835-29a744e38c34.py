import sand3d as s3d

BASE_LEN = 40.0
BASE_WID = 40.0
THICKNESS = 2.0
CORNER_FILLET = 4.0
FIN_LEN = 50.0
FIN_WID = 12.0
FIN_LATERAL_OFFSET = 5.0
FIN_CHAMFER = 0.3
HOLE_DIA = 5.0
HOLE_OFFSET = 10.0
BOSS_DIA = 10.0
SLOT_WIDTH = 2.0
SLOT_CUT_LEN = FIN_LEN - 10.0

base = s3d.extrude("Base", s3d.rect(BASE_LEN, BASE_WID, r=CORNER_FILLET), THICKNESS)
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
s3d.join(base, s3d.cylinder("Boss", BOSS_DIA, THICKNESS))

def fin(angle, offset):
    piece = s3d.extrude("Fin", s3d.rect(FIN_WID, FIN_LEN, chamfer=FIN_CHAMFER), THICKNESS)
    slot = s3d.extrude("Slot", s3d.rect(SLOT_WIDTH, SLOT_CUT_LEN), THICKNESS * 1.1)
    s3d.cut(piece, s3d.at(slot, z=-THICKNESS * 0.05))
    piece = s3d.at(piece, rz=angle, x=offset, y=BASE_WID / 2 + FIN_WID / 2)
    s3d.join(base, piece)

fin(0, 0)
fin(90, FIN_LATERAL_OFFSET)
fin(180, 0)
fin(270, -FIN_LATERAL_OFFSET)