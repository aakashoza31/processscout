import sand3d as s3d
LEG_LENGTH_A = 80.0
LEG_LENGTH_B = 60.0
LEG_THICKNESS = 12.0
BRACKET_THICKNESS = 8.0
BOSS_RADIUS = 10.0
BOSS_DEPTH = 4.0
CHAMFER_DISTANCE = 5.0
EDGE_CLEARANCE = 5.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 3
bracket = s3d.extrude("LBracket", s3d.poly([(-40.0, -30.0), (40.0, -30.0), (40.0, -18.0), (-28.0, -18.0), (-28.0, 30.0), (-40.0, 30.0)]), BRACKET_THICKNESS)
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="side")
spacing = (LEG_LENGTH_A - 2 * EDGE_CLEARANCE - HOLE_DIAMETER) / (HOLE_COUNT - 1)
s3d.hole(bracket, HOLE_DIAMETER, on=[(-35.0, -24.0), (0.0, -24.0), (35.0, -24.0), (-34.0, -25.0), (-34.0, 10.0), (-34.0, 45.0)])