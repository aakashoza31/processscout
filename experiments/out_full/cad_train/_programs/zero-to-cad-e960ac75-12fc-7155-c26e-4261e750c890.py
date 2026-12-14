import sand3d as s3d
OUTER_DIAMETER = 80.0
HEIGHT = 20.0
WALL_THICKNESS = 2.0
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 3.0
RIB_WIDTH = 6.0
RIB_COUNT = 6
LID_FIXER_HOLE_DIAMETER = 4.0
LID_FIXER_HOLE_DEPTH = 6.0
LID_FIXER_HOLE_ANGLE = 0.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.cylinder("Part", OUTER_DIAMETER, HEIGHT)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, HEIGHT), z=HEIGHT / 2, on=s3d.ring(RIB_COUNT, inner_radius - RIB_THICKNESS / 2))
s3d.join(body, ribs)
cavity = s3d.at(s3d.cylinder("Interior cavity", inner_radius * 2, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
s3d.hole(body, LID_FIXER_HOLE_DIAMETER, depth=HEIGHT, cbore=(LID_FIXER_HOLE_DIAMETER + 2, LID_FIXER_HOLE_DEPTH), on=s3d.ring(2, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, start=LID_FIXER_HOLE_ANGLE))