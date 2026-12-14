import sand3d as s3d

LENGTH = 80.0
OUTER = 40.0
THICKNESS = 3.0
INNER = OUTER - 2 * THICKNESS
RIB_W = 6.0
RIB_H = 6.0
RIB_MARGIN = THICKNESS + 1.0
SLOT_W = 4.0
SLOT_H = 10.0
SLOT_SPACING = 12.0

rib_len = LENGTH - 2 * RIB_MARGIN
num_slots = int((LENGTH - 2 * THICKNESS) / SLOT_SPACING)
cage = s3d.box("Outer shell", LENGTH, OUTER, OUTER)
void = s3d.at(s3d.box("Inner void", LENGTH, INNER, INNER), z=THICKNESS)
s3d.cut(cage, void)
rib = s3d.at(s3d.box("Central rib", RIB_W, RIB_H, rib_len), z=OUTER / 2)
s3d.join(cage, rib)
slot_depth = THICKNESS + 1.0
slots = s3d.at(s3d.box("Slot cutter", SLOT_W, slot_depth, SLOT_H), on=s3d.grid(num_slots, 1, SLOT_SPACING).move(x=(num_slots - 1) * SLOT_SPACING / 2, y=OUTER / 2 - slot_depth / 2 + 0.001), z=OUTER / 2 - SLOT_H / 2)
s3d.cut(cage, slots)