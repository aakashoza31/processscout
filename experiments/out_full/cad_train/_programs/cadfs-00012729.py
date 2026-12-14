import sand3d as s3d

WIDTH = 18.0
DEPTH = 22.0
HEIGHT = 47.0
FRONT_HOLE_RADIUS = 5.0
FRONT_HOLE_Z = 20.0
UPPER_HOLE_RADIUS = 4.0
UPPER_HOLE_Z = 46.0
SIDE_HOLE_RADIUS = 4.0
TOP_RECESS_RADIUS = 11.0
TOP_RECESS_DEPTH = 2.0

part = s3d.box("ParametricPart", WIDTH, DEPTH, HEIGHT)
s3d.hole(part, FRONT_HOLE_RADIUS * 2, on=s3d.Frame((0, -DEPTH / 2, FRONT_HOLE_Z), normal=(0, -1, 0)), depth=None)
s3d.hole(part, UPPER_HOLE_RADIUS * 2, on=s3d.Frame((0, -DEPTH / 2, UPPER_HOLE_Z), normal=(0, -1, 0)), depth=None)
side_frames = [s3d.Frame((WIDTH / 2, y - DEPTH / 2, HEIGHT / 2), normal=(1, 0, 0)) for y in (10.0, 30.0)]
s3d.hole(part, SIDE_HOLE_RADIUS * 2, on=side_frames, depth=None)
recess = s3d.at(s3d.cylinder("TopRecessTool", TOP_RECESS_RADIUS * 2, TOP_RECESS_DEPTH), x=0, y=DEPTH / 2 - 2, z=HEIGHT - TOP_RECESS_DEPTH)
s3d.cut(part, recess)