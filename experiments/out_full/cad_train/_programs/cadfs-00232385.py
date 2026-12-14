import sand3d as s3d

PART_WIDTH = 101.6
PART_HEIGHT = 76.2
PART_DEPTH = 50.8
CORNER_RADIUS = 3.175
FRONT_CHAMFER = 0.762
HOLE_DIAMETER = 12.7
COUNTERBORE_DIAMETER = 19.05
COUNTERBORE_DEPTH = 6.35

plate = s3d.extrude("ParametricBlock", s3d.rect(PART_WIDTH, PART_HEIGHT, r=CORNER_RADIUS), PART_DEPTH)
s3d.transform(plate, mirror="z")
s3d.chamfer(plate, FRONT_CHAMFER, edges="bottom")
s3d.hole(plate, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=plate.face("bottom"))