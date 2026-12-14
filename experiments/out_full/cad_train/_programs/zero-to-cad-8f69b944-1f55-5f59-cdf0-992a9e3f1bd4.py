import sand3d as s3d

HOUSING_LENGTH = 80.0
INLET_WIDTH = 30.0
INLET_HEIGHT = 30.0
OUTLET_WIDTH = 60.0
OUTLET_HEIGHT = 45.0
NOTCH_WIDTH = 5.0
NOTCH_DEPTH = 8.0
HOLE_DIAMETER = 8.0
CHAMFER_DISTANCE = 2.0

housing = s3d.loft("Housing",
    s3d.at(s3d.rect(INLET_WIDTH, INLET_HEIGHT), z=0),
    s3d.at(s3d.rect(OUTLET_WIDTH, OUTLET_HEIGHT), z=HOUSING_LENGTH))
notch = s3d.at(s3d.box("Notch", NOTCH_WIDTH + HOUSING_LENGTH, NOTCH_DEPTH, HOUSING_LENGTH),
               x=INLET_WIDTH / 2 - NOTCH_WIDTH / 2 + HOUSING_LENGTH / 2)
housing = s3d.cut(housing, notch)
s3d.hole(housing, HOLE_DIAMETER, on=(-INLET_WIDTH / 2 + 10.0, 0))
s3d.chamfer(housing, CHAMFER_DISTANCE, edges="end")