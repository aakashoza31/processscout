import sand3d as s3d
PLATE_OD = 80.0
PLATE_ID = 20.0
PLATE_TH = 10.0
RIM_CHAMFER = 2.0
GROOVE_RADIUS = 35.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 3.0
COUNTERBORE_D = 30.0
COUNTERBORE_DEPTH = 5.0
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0
AVAILABLE_RADIUS = (PLATE_OD - PLATE_ID) / 2
NUM_RIBS = int((AVAILABLE_RADIUS * 2) // (RIB_SPACING + RIB_WIDTH))
plate = s3d.tube("plate", PLATE_OD, PLATE_ID, PLATE_TH)
rim = s3d.tube("rim recess", PLATE_OD, PLATE_OD - 2 * RIM_CHAMFER, RIM_CHAMFER)
rim = s3d.at(rim, z=PLATE_TH - RIM_CHAMFER)
s3d.cut(plate, rim)
groove = s3d.tube("groove", GROOVE_RADIUS * 2 + GROOVE_WIDTH, GROOVE_RADIUS * 2 - GROOVE_WIDTH, GROOVE_DEPTH)
groove = s3d.at(groove, z=PLATE_TH - GROOVE_DEPTH)
s3d.cut(plate, groove)
s3d.hole(plate, COUNTERBORE_D, depth=COUNTERBORE_DEPTH, on=plate.face("top"))
ribs = [s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=-AVAILABLE_RADIUS + (RIB_SPACING + RIB_WIDTH) * i + RIB_SPACING / 2) for i in range(NUM_RIBS)]
s3d.join(plate, ribs)