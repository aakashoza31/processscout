import sand3d as s3d

CROSS_WIDTH = 50.0
CROSS_THICK = 12.0
WALL_THICK = 3.0
LENGTH = 80.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 60.0
HOLE_DIA = 10.0
HOLE_OFFSET = 15.0
CHAMFER_SZ = 1.5
RIB_W = 10.0
RIB_H = 10.0
RIB_T = 4.0
RIB_GAP = 5.0

INNER_WIDTH = CROSS_WIDTH - 2 * WALL_THICK
INNER_THICK = CROSS_THICK - 2 * WALL_THICK
RIB_Z = LENGTH / 2 - RIB_T / 2

outer = s3d.extrude("outer horizontal", s3d.rect(CROSS_WIDTH, CROSS_THICK), LENGTH)
outer = s3d.join(outer, s3d.extrude("outer vertical", s3d.rect(CROSS_THICK, CROSS_WIDTH), LENGTH))
s3d.chamfer(outer, CHAMFER_SZ)
inner = s3d.extrude("inner horizontal", s3d.rect(INNER_WIDTH, INNER_THICK), LENGTH)
inner = s3d.join(inner, s3d.extrude("inner vertical", s3d.rect(INNER_THICK, INNER_WIDTH), LENGTH))
s3d.cut(outer, inner)
s3d.cut(outer, s3d.extrude("central slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), LENGTH, both=True, on=s3d.Frame((0, 0, LENGTH / 2))))
s3d.hole(outer, HOLE_DIA, on=[(HOLE_OFFSET, 0), (-HOLE_OFFSET, 0), (0, HOLE_OFFSET), (0, -HOLE_OFFSET)])
rib_frames = [s3d.Frame((HOLE_OFFSET + RIB_GAP + WALL_THICK, 0, RIB_Z)), s3d.Frame((-(HOLE_OFFSET + RIB_GAP + WALL_THICK), 0, RIB_Z)), s3d.Frame((0, HOLE_OFFSET + RIB_GAP + WALL_THICK, RIB_Z)), s3d.Frame((0, -(HOLE_OFFSET + RIB_GAP + WALL_THICK), RIB_Z))]
ribs = s3d.at(s3d.box("rib", RIB_W, RIB_H, RIB_T), on=rib_frames)
s3d.join(outer, ribs)