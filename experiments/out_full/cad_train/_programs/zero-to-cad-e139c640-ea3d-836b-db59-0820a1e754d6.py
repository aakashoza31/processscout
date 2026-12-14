import sand3d as s3d
import math

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
THICKNESS = 8.0
FILLET_RADIUS = 5.0
CHAMFER_DIST = 0.5
POCKET_LEN = 30.0
POCKET_WID = 15.0
POCKET_DEPTH = THICKNESS - 2.0
INSERT_OFFSET = 15.0
INSERT_DIA = 3.0
COUNTERSINK_DIA = 5.5
COUNTERSINK_ANGLE = 82.0
RIB_THICKNESS = THICKNESS / 2.0
RIB_WIDTH = THICKNESS / 2.0
RIB_HEIGHT = LEG_LENGTH - 2 * INSERT_OFFSET

horizontal = s3d.box("horizontal leg", LEG_LENGTH, THICKNESS, THICKNESS)
vertical = s3d.box("vertical leg", THICKNESS, LEG_LENGTH, THICKNESS)
plate = s3d.join(horizontal, vertical)
corner = s3d.at(s3d.cylinder("inside corner cutter", 2 * FILLET_RADIUS, THICKNESS * 2), x=THICKNESS/2, y=THICKNESS/2, z=-THICKNESS/2)
plate = s3d.cut(plate, corner)
s3d.chamfer(plate, CHAMFER_DIST)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_LEN, POCKET_WID, POCKET_DEPTH), y=5, z=THICKNESS-POCKET_DEPTH)
plate = s3d.cut(plate, pocket)
s3d.hole(plate, INSERT_DIA, depth=INSERT_DIA*2, csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE), on=[s3d.Frame((-LEG_LENGTH/2+INSERT_OFFSET, 5, THICKNESS)), s3d.Frame((0, -LEG_LENGTH/2+INSERT_OFFSET+5, THICKNESS))])
plate = s3d.at(plate, y=5, z=RIB_THICKNESS)
rib = s3d.at(s3d.box("reinforcing rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=-LEG_LENGTH/2+INSERT_OFFSET, y=-LEG_LENGTH/2+INSERT_OFFSET+5, z=0)
plate = s3d.join(plate, rib)