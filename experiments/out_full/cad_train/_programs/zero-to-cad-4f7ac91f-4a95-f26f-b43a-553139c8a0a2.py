import sand3d as s3d
import math
LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
LEG_THICKNESS = 8.0
GUSSET_EXTENSION = 30.0
GUSSET_THICKNESS = 8.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0
HOLE_EDGE_MARGIN = 8.0
CHAMFER_SIZE = 2.0
CBORE_DIAMETER = 8.5
CBORE_DEPTH = 4.0

plate = s3d.extrude("L_bracket", s3d.poly([(-40, -40), (40, -40), (40, -20), (10, -20), (-20, 10), (-20, 40), (-40, 40)]), LEG_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE)
positions = [(-32, -30), (-7, -30), (18, -30), (-30, -32), (-30, -7), (-30, 18)]
s3d.hole(plate, HOLE_DIAMETER, on=positions)
underside = [s3d.Frame((x, y, 0), normal=(0, 0, -1)) for x, y in positions]
s3d.hole(plate, HOLE_DIAMETER, depth=LEG_THICKNESS, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=underside)