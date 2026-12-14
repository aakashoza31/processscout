import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 50.0
BRACKET_HEIGHT = 20.0
WALL_THICKNESS = 2.0
PIN_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 1.0

profile = s3d.poly([
    (0, 0), (BRACKET_WIDTH, 0), (BRACKET_WIDTH, BRACKET_HEIGHT),
    s3d.spline([(50, 20), (40, 20), (30, 25), (20, 30), (10, 25), (0, 20)])
])
inner = s3d.poly([
    (2, 1.6), (48, 1.6), (48, 19.2),
    s3d.spline([(48, 19.2), (38.8, 19.2), (29.6, 23.8), (20.4, 28.4), (11.2, 23.8), (2, 19.2)])
])
outer = s3d.extrude("BrakeCaliperBracket", profile, BRACKET_LENGTH)
cavity = s3d.at(s3d.extrude("InternalShellCavity", inner, BRACKET_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, PIN_HOLE_DIAMETER, on=s3d.Frame((0, -5, BRACKET_LENGTH / 2), normal=(0, 1, 0)))
s3d.chamfer(outer, CHAMFER_SIZE, edges="side", angle=20)
s3d.transform(outer, x=-BRACKET_WIDTH / 2, y=-15)