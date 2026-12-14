import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 4.0
WEB_WIDTH = 20.0
WEB_DEPTH = PLATE_DEPTH
WEB_HEIGHT = 8.0
HOLE_DIA = 6.0
HOLE_PITCH = 30.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 4.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0

base = s3d.box("Base plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.pocket(base, s3d.rect(PLATE_WIDTH * 0.6, PLATE_DEPTH * 0.3), depth=PLATE_THICKNESS * 0.5, on=base.face("top"))
web = s3d.at(s3d.box("Web", WEB_WIDTH, WEB_DEPTH, WEB_HEIGHT), z=0)
s3d.join(base, web)
rib = s3d.at(s3d.box("Transverse rib", RIB_THICKNESS, PLATE_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 2, HOLE_PITCH, HOLE_PITCH))
s3d.hole(base, SLOT_WIDTH, on=[(-((SLOT_LENGTH - SLOT_WIDTH) / 2), 0), ((SLOT_LENGTH - SLOT_WIDTH) / 2, 0)])
s3d.cut(base, s3d.extrude("Slot center cutter", s3d.rect(SLOT_LENGTH - SLOT_WIDTH, SLOT_WIDTH), PLATE_THICKNESS + WEB_HEIGHT + RIB_HEIGHT + 2 * (PLATE_THICKNESS + WEB_HEIGHT + RIB_HEIGHT)))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")