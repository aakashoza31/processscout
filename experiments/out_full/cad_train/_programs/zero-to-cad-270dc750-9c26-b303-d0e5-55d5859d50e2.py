import sand3d as s3d

BASE = 80.0
HEIGHT = 60.0
THICKNESS = 6.0
TAB_WIDTH = 12.0
TAB_LENGTH = 30.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 4.5
CHAMFER = 1.0
HOLE1_X = 20.0
HOLE1_Y = 20.0
HOLE2_X = 55.0
HOLE2_Y = 20.0

plate = s3d.extrude("Plate", s3d.poly([(-40, -15), (-6, -15), (-6, -45), (6, -45), (6, -15), (40, -15), (-40, 45)]), THICKNESS)
s3d.chamfer(plate, CHAMFER)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-BASE / 2 + HOLE1_X, HOLE1_Y - 15), (-BASE / 2 + HOLE2_X, HOLE2_Y - 15)])