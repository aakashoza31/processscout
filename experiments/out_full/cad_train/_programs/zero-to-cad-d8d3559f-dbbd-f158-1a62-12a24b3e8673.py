import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 10.0
RIB_HEIGHT = 4.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 3.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_START_OFFSET = 10.0
CHAMFER_OUTER = 0.8
FILLET_RIB_TOP = 0.4
SIDE_RIB_WIDTH = 5.0
SIDE_RIB_HEIGHT = 3.0
COUNTERBORE_DIAMETER = 6.5
COUNTERBORE_DEPTH = 2.0

plate = s3d.extrude("base plate", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=BASE_THICKNESS)
rib = s3d.extrude("central rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT)
s3d.join(plate, rib)
s3d.hole(plate, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=(0, 0, BASE_THICKNESS))
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
side_ribs = s3d.at(s3d.extrude("side rib", s3d.rect(SIDE_RIB_WIDTH, RIB_THICKNESS), SIDE_RIB_HEIGHT), x=BASE_LENGTH/4, z=BASE_THICKNESS)
s3d.join(plate, side_ribs, s3d.transform(s3d.copy(side_ribs), mirror="x"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(x=-BASE_LENGTH/2+HOLE_START_OFFSET))
s3d.chamfer(plate, CHAMFER_OUTER, edges="side", angle=30)
s3d.fillet(plate, FILLET_RIB_TOP, edges="top")