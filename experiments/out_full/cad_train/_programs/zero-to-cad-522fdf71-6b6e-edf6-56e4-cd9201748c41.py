import sand3d as s3d
PLATE_LEN = 80.0
PLATE_WID = 80.0
THICKNESS = 6.0
DIAMOND_DIAG = 30.0
SLOT_LEN = 30.0
SLOT_WIDTH = 8.0
SLOT_OFFSET = 20.0
HOLE_DIA = 5.0
CORNER_OFFSET = 10.0
CHAMFER = 2.0
RIB_THICK = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0
base = s3d.extrude("Plate", s3d.rect(PLATE_LEN, PLATE_WID, chamfer=CHAMFER), THICKNESS)
s3d.cut(base, s3d.extrude("diamond cutter", s3d.polygon(4, DIAMOND_DIAG / 2), THICKNESS + 2.0, on=s3d.Frame((0, 0, -1)).turn(rz=45)))
s3d.pocket(base, s3d.rect(SLOT_LEN, SLOT_WIDTH), depth=THICKNESS, on=s3d.Frame((0, SLOT_OFFSET, THICKNESS)))
s3d.pocket(base, s3d.rect(SLOT_LEN, SLOT_WIDTH), depth=THICKNESS, on=s3d.Frame((0, -SLOT_OFFSET, THICKNESS)))
s3d.pocket(base, s3d.rect(SLOT_LEN, SLOT_WIDTH), depth=THICKNESS, on=s3d.Frame((SLOT_OFFSET, 0, THICKNESS)).turn(rz=90))
s3d.pocket(base, s3d.rect(SLOT_LEN, SLOT_WIDTH), depth=THICKNESS, on=s3d.Frame((-SLOT_OFFSET, 0, THICKNESS)).turn(rz=90))
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 2, 2 * CORNER_OFFSET, 2 * CORNER_OFFSET))
ribs = s3d.at(s3d.box("rib", PLATE_LEN, RIB_THICK, RIB_HEIGHT), on=s3d.grid(1, 2, 0, 2 * RIB_SPACING), z=THICKNESS)
ribs2 = s3d.at(s3d.box("rib cross", RIB_THICK, PLATE_WID, RIB_HEIGHT), on=s3d.grid(2, 1, 2 * RIB_SPACING, 0), z=THICKNESS)
s3d.join(base, ribs, ribs2)