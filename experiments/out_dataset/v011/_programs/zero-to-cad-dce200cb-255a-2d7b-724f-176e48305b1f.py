import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
LEG_WIDTH = 20.0
LEG_THICKNESS = 8.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
EDGE_CLEARANCE = 5.0
POCKET_WIDTH_FACTOR = 0.6
POCKET_HEIGHT_FACTOR = 0.4
POCKET_DEPTH = 3.0

pocket_width = LEG_WIDTH * POCKET_WIDTH_FACTOR
pocket_height = OVERALL_HEIGHT * POCKET_HEIGHT_FACTOR
cavity_height = LEG_THICKNESS - 2 * WALL_THICKNESS
outer = s3d.poly([(-40, -30), (40, -30), (40, -10), (-20, -10), (-20, 30), (-40, 30)])
part = s3d.extrude("LBrace", outer, LEG_THICKNESS)
inner = s3d.poly([(-38, -28), (38, -28), (38, -12), (-22, -12), (-22, 28), (-38, 28)])
cavity = s3d.at(s3d.extrude("ShellCavity", inner, cavity_height), z=WALL_THICKNESS)
s3d.cut(part, cavity)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 2, OVERALL_WIDTH * 0.5, LEG_WIDTH * 0.33).move(y=-20 + LEG_WIDTH * 0.495))
s3d.pocket(part, s3d.rect(pocket_width, pocket_height), depth=POCKET_DEPTH, on=s3d.bbox(part, "+X").move(x=-20, y=LEG_THICKNESS / 2))