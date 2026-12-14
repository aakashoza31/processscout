import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 8.0
BOSS_DIAMETER = 12.0
SLOT_LENGTH = 70.0
SLOT_WIDTH = 6.0
SLOT_CENTER_X = 0.0
CHAMFER_DISTANCE = 1.5
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_COUNTERSINK_DIA = 8.0
MOUNTING_COUNTERSINK_DEPTH = 2.0
MOUNTING_HOLE_SPACING = 50.0
RIB_WIDTH = 10.0
RIB_DEPTH = 30.0
RIB_HEIGHT = 2.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=45)
slot = s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT), z=0)
s3d.cut(plate, slot)
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
s3d.join(plate, rib)
bottom_frames = s3d.grid(2, 1, MOUNTING_HOLE_SPACING, on=s3d.Frame((0, 0, RIB_HEIGHT), normal=(0, 0, -1)))
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=bottom_frames, csk=(MOUNTING_COUNTERSINK_DIA, 90))