import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 60.0
THICKNESS = 8.0
POCKET_DIAMETER = 40.0
POCKET_DEPTH = 5.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 3.0
HOLE_OFFSET_X = 30.0
NOTCH_WIDTH = 8.0
NOTCH_DEPTH = 4.0
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 4.0
CHAMFER_SIZE = 1.0
POCKET_FILLET = 0.8

plate = s3d.at(s3d.extrude("base", s3d.rect(OVERALL_LENGTH, OVERALL_WIDTH, chamfer=CHAMFER_SIZE), THICKNESS), z=RIB_HEIGHT)
notches = s3d.at(s3d.box("notch", NOTCH_WIDTH, OVERALL_WIDTH - 20, THICKNESS), x=OVERALL_LENGTH / 2 - NOTCH_WIDTH / 2)
notch_other = s3d.at(s3d.box("notch", NOTCH_WIDTH, OVERALL_WIDTH - 20, THICKNESS), x=-(OVERALL_LENGTH / 2 - NOTCH_WIDTH / 2))
s3d.cut(plate, notches, notch_other)
s3d.hole(plate, POCKET_DIAMETER, depth=THICKNESS, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((-HOLE_OFFSET_X, 0, 4 + THICKNESS)), s3d.Frame((HOLE_OFFSET_X, 0, 4 + THICKNESS))], cbore=(COUNTERBORE_DIAMETER, THICKNESS - COUNTERBORE_DEPTH))
rib_y = OVERALL_WIDTH / 2 - RIB_WIDTH / 2
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=[s3d.Frame((0, rib_y, 0)), s3d.Frame((0, -rib_y, 0))])
s3d.join(plate, ribs)
s3d.fillet(plate, POCKET_FILLET, edges="top bottom")