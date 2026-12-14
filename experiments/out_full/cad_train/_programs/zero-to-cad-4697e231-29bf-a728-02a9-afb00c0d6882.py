import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.5
HEIGHT = 40.0
FLANGE_RADIUS = 35.0
FLANGE_THICKNESS = 5.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET = OUTER_RADIUS - WALL_THICKNESS / 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
INNER_CAVITY_HEIGHT = HEIGHT + FLANGE_THICKNESS - WALL_THICKNESS
HOLE_DEPTH = 2 * OUTER_RADIUS

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, HEIGHT)
flange = s3d.at(s3d.cylinder("Flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=HEIGHT)
s3d.join(body, flange)
s3d.hole(body, 2 * INNER_RADIUS, depth=INNER_CAVITY_HEIGHT, on=(0, 0, WALL_THICKNESS))
radial_frames = [s3d.Frame((0, HOLE_OFFSET, HEIGHT / 2), normal=(1, 0, 0)), s3d.Frame((0, -HOLE_OFFSET, HEIGHT / 2), normal=(1, 0, 0))]
radial_tool = s3d.cylinder("Radial hole tool", HOLE_DIAMETER, HOLE_DEPTH)
s3d.cut(body, s3d.at(radial_tool, on=radial_frames))
s3d.chamfer(body, CHAMFER_DISTANCE, angle=20)