import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 5.0
HEM_RADIUS = 8.0
MARGIN = HEM_RADIUS + 2.0
SLOT_LEN = 15.0
SLOT_WID = 5.0
SLOT_COUNT = 3
PIVOT_DIA = 6.0
CHAMFER = 0.5
RIB_W = 8.0
RIB_T = 5.0
RIB_H = 10.0
RIB_SPACING = 20.0
RIB_COUNT = int((LENGTH - 2 * MARGIN) // RIB_SPACING) + 1
CUTTER_EXTRA = THICKNESS
CUTTER_DEPTH = THICKNESS + CUTTER_EXTRA
RIB_CUTTER_DEPTH = RIB_H + CUTTER_EXTRA

plate = s3d.extrude("Result", s3d.rect(LENGTH, WIDTH, r=HEM_RADIUS), THICKNESS)
s3d.cut(plate, s3d.at(s3d.extrude("Slot cutters", s3d.rect(SLOT_LEN, SLOT_WID), CUTTER_DEPTH), on=s3d.grid(SLOT_COUNT, 1, (LENGTH - 2 * MARGIN) / (SLOT_COUNT - 1)), z=-CUTTER_EXTRA))
s3d.hole(plate, PIVOT_DIA)
ribs = s3d.at(s3d.extrude("Rib cutters", s3d.rect(RIB_W, RIB_T), RIB_CUTTER_DEPTH), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=THICKNESS - RIB_H)
s3d.cut(plate, ribs)
s3d.chamfer(plate, CHAMFER, angle=45)