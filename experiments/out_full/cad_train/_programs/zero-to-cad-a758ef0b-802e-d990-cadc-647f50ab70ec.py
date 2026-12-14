import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 30.0
HOLE_PITCH_X = 15.0
HOLE_PITCH_Y = 15.0
NUM_HOLES_X = 3
NUM_HOLES_Y = 2
HOLE_DIAMETER = 6.0
CHAMFER_DIST = 3.0

housing = s3d.box("Housing", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(housing, CHAMFER_DIST)
inner_width = WIDTH - 2 * WALL_THICKNESS
inner_depth = DEPTH - 2 * WALL_THICKNESS
inner_height = HEIGHT - 2 * WALL_THICKNESS
inner_chamfer = CHAMFER_DIST - WALL_THICKNESS
cavity = s3d.box("Cavity", inner_width, inner_depth, inner_height)
s3d.chamfer(cavity, inner_chamfer)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(housing, cavity)
rib_length = DEPTH - 2 * WALL_THICKNESS
rib = s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT)
s3d.at(rib, z=HEIGHT)
s3d.join(housing, rib)
triangle = s3d.extrude("Triangle cutter", s3d.polygon(3, HOLE_DIAMETER), DEPTH + 2 * WALL_THICKNESS, both=True)
s3d.at(triangle, rx=90)
frames = s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_PITCH_X, HOLE_PITCH_Y).move(z=HEIGHT / 2)
cutters = s3d.at(triangle, on=frames)
s3d.cut(housing, cutters)