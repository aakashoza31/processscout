import sand3d as s3d

LEG_LONG = 80.0
LEG_SHORT = 60.0
BAR_THICKNESS = 20.0
WALL_THICKNESS = 2.0
EXTRUSION_LENGTH = 30.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 13.0

outer = s3d.extrude("L shell", s3d.poly([(-40, -30), (40, -30), (40, -10), (-20, -10), (-20, 30), (-40, 30)], chamfer=CHAMFER_DISTANCE), EXTRUSION_LENGTH)
cavity = s3d.extrude("Enclosed cavity", s3d.poly([(-38, -28), (38, -28), (38, -12), (-22, -12), (-22, 28), (-38, 28)], chamfer=CHAMFER_DISTANCE), EXTRUSION_LENGTH - 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIAMETER + 2 * (WALL_THICKNESS + CHAMFER_DISTANCE), on=(-38, -28))