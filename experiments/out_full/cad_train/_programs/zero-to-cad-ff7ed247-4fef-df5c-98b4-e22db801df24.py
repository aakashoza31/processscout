import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 6.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 4.0
SCREW_HOLE_DIAMETER = 3.0
SCREW_CBORE_DIAMETER = 5.5
SCREW_CBORE_DEPTH = 3.0
SCREW_MARGIN = 5.0
CHAMFER = 0.3

plate = s3d.extrude("Part", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER), BASE_THICKNESS)
s3d.at(plate, z=0)
ribs = s3d.at(s3d.box("Rib", BASE_WIDTH, RIB_WIDTH, RIB_HEIGHT), y=BASE_DEPTH/2-RIB_WIDTH/2, z=BASE_THICKNESS)
other_rib = s3d.at(s3d.box("Rib", BASE_WIDTH, RIB_WIDTH, RIB_HEIGHT), y=-(BASE_DEPTH/2-RIB_WIDTH/2), z=BASE_THICKNESS)
s3d.join(plate, ribs, other_rib)
s3d.hole(plate, SLOT_WIDTH, on=(0,0), depth=BASE_THICKNESS+2*CHAMFER)
# Slot is a round-ended profile cut through the plate.
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=BASE_THICKNESS, on=plate.face("top"))
frames = s3d.grid(2, 2, BASE_WIDTH-2*SCREW_MARGIN, BASE_DEPTH-2*SCREW_MARGIN)
s3d.hole(plate, SCREW_HOLE_DIAMETER, on=frames, cbore=(SCREW_CBORE_DIAMETER, SCREW_CBORE_DEPTH))
s3d.chamfer(plate, CHAMFER, edges="top")