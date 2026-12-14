import sand3d as s3d

HORIZONTAL_LEG_LENGTH = 80.0
VERTICAL_LEG_LENGTH = 70.0
LEG_THICKNESS = 10.0
LEG_WIDTH = 20.0
GUSSET_THICKNESS = 3.0
HOLE_DIAMETER = 5.0
HOLE_CLEARANCE = 5.2
HOLE_SPACING = 20.0
CHAMFER_SIZE = 1.0

bracket = s3d.extrude("LBracket", s3d.poly([
    (-40, -35), (40, -35), (40, -25), (-30, -25),
    (-30, 35), (-40, 35)
], chamfer=CHAMFER_SIZE), LEG_WIDTH)
s3d.hole(bracket, HOLE_CLEARANCE, on=s3d.grid(3, 1, HOLE_SPACING).move(y=-30))
s3d.hole(bracket, HOLE_CLEARANCE, on=s3d.grid(1, 3, 0, HOLE_SPACING).move(x=-35, y=5))