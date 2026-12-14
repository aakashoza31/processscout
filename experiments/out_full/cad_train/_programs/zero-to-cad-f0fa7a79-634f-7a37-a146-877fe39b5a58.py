import sand3d as s3d

BASE_SIDE = 50.0
BASE_THICKNESS = 10.0
DISH_RADIUS = 18.0
DISH_DEPTH = 2.0
CLEARANCE_HOLE_DIA = 5.0

plate = s3d.box("Plate", BASE_SIDE, BASE_SIDE, BASE_THICKNESS)
s3d.pocket(plate, s3d.circle(2 * DISH_RADIUS), depth=DISH_DEPTH, on=plate.face("top"))
s3d.hole(plate, CLEARANCE_HOLE_DIA)