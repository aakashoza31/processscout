import sand3d as s3d

OUTER_WIDTH = 50.0
LOWER_HEIGHT = 20.0
UPPER_HEIGHT = 50.0
UPRIGHT_WIDTH = 20.0
CHAMFER_WIDTH = 5.0
PLATE_THICKNESS = 3.0
HOLE_RADIUS = 2.0

plate = s3d.extrude("ParametricPlate", s3d.poly([
    (-15, 45), (-10, 50), (-5, 45), (-5, 20),
    (10, 20), (15, 15), (15, 5), (10, 0), (-10, 0), (-15, 5)
]), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-13, 38.99), (14.12, 12.0), (-13, 12.0)])