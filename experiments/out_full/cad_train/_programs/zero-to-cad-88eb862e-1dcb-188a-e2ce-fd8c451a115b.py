import sand3d as s3d

LEG_WIDTH = 20.0
LEG_LENGTH_X = 70.0
LEG_LENGTH_Y = 60.0
BRACKET_DEPTH = 15.0
WALL_THICKNESS = 3.0
CHAMFER = 0.8
PAD_WIDTH = 30.0
PAD_LENGTH = 30.0
PAD_DEPTH = 4.0
HOLE_DIAMETER = 6.0
CBORE_DIAMETER = 10.0
CBORE_DEPTH = 2.0
HOLE_OFFSET = 5.0
RIB_HEIGHT = 2.0

body = s3d.box("bracket", LEG_WIDTH, LEG_LENGTH_Y, BRACKET_DEPTH)
s3d.at(body, z=-BRACKET_DEPTH / 2)
horizontal = s3d.box("horizontal", LEG_LENGTH_X, LEG_WIDTH, BRACKET_DEPTH)
s3d.at(horizontal, z=-BRACKET_DEPTH / 2)
s3d.join(body, horizontal)
s3d.chamfer(body, CHAMFER, angle=30)
inner = s3d.box("inner vertical", LEG_WIDTH - 2 * WALL_THICKNESS, LEG_LENGTH_Y - 2 * WALL_THICKNESS, BRACKET_DEPTH)
s3d.at(inner, z=WALL_THICKNESS - BRACKET_DEPTH / 2)
inner_h = s3d.box("inner horizontal", LEG_LENGTH_X - 2 * WALL_THICKNESS, LEG_WIDTH - 2 * WALL_THICKNESS, BRACKET_DEPTH)
s3d.at(inner_h, z=WALL_THICKNESS - BRACKET_DEPTH / 2)
s3d.join(inner, inner_h)
s3d.cut(body, inner)
hole_frames = [s3d.Frame((-LEG_WIDTH / 2 + HOLE_OFFSET, LEG_LENGTH_Y / 2, -LEG_WIDTH / 2 + HOLE_OFFSET), (0, 1, 0)), s3d.Frame((-LEG_WIDTH / 2 + HOLE_OFFSET, LEG_LENGTH_Y / 2, LEG_LENGTH_Y / 2 - HOLE_OFFSET), (0, 1, 0)), s3d.Frame((LEG_WIDTH / 2 + HOLE_OFFSET, LEG_LENGTH_Y / 2, -LEG_WIDTH / 2 + HOLE_OFFSET), (0, 1, 0)), s3d.Frame((LEG_LENGTH_X / 2 - HOLE_OFFSET, LEG_LENGTH_Y / 2, -LEG_WIDTH / 2 + HOLE_OFFSET), (0, 1, 0))]
s3d.hole(body, HOLE_DIAMETER, depth=BRACKET_DEPTH + WALL_THICKNESS, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=hole_frames)
recess = s3d.box("pad recess", PAD_WIDTH, PAD_LENGTH, PAD_DEPTH)
s3d.at(recess, z=BRACKET_DEPTH / 2 - PAD_DEPTH)
s3d.cut(body, recess)
rib = s3d.box("rib", WALL_THICKNESS, RIB_HEIGHT, LEG_LENGTH_Y - LEG_WIDTH)
s3d.at(rib, x=-LEG_WIDTH / 2 + WALL_THICKNESS / 2, y=-LEG_LENGTH_Y / 2 - RIB_HEIGHT / 2, z=-(LEG_LENGTH_Y - LEG_WIDTH) / 2)
s3d.join(body, rib)
s3d.transform(body, z=20)