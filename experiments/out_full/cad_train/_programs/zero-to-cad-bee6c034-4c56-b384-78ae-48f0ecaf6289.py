import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 5.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 6.0
HOLE_EDGE_DISTANCE = 12.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("ParametricPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
s3d.at(plate, z=RIB_HEIGHT / 2)
s3d.pocket(plate, s3d.rect(PLATE_LENGTH * 0.6, PLATE_WIDTH * 0.4, chamfer=CHAMFER_DISTANCE), depth=PLATE_THICKNESS * 0.5)
s3d.hole(plate, HOLE_DIAMETER, on=[(-42, -36), (-42, 0), (-28, -36), (-28, 0), (-14, -36), (-14, 0)])

def x_rib(y):
    return s3d.at(s3d.box("XRib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=y)

def y_rib(x):
    return s3d.at(s3d.box("YRib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), x=x)

ribs = [x_rib(-28), x_rib(-12), x_rib(4), x_rib(20), y_rib(-38), y_rib(-22), y_rib(-6), y_rib(10), y_rib(26)]
s3d.join(plate, ribs)