import sand3d as s3d

WIDTH = 70.0
DEPTH = 40.0
HEIGHT = 30.0
FLANGE_THICKNESS = 8.0
WALL_THICKNESS = 2.0
VENT_HOLE_DIA = 3.0
VENT_SPACING = 10.0
REINF_THICKNESS = 4.0
CHAMFER = 1.0

base = s3d.box("base", WIDTH, DEPTH, HEIGHT / 2)
left_wall = s3d.at(s3d.box("flange", FLANGE_THICKNESS, DEPTH, HEIGHT / 2), x=-WIDTH / 2 + FLANGE_THICKNESS / 2, z=HEIGHT / 2)
right_wall = s3d.at(s3d.box("reinforcing wall", REINF_THICKNESS, DEPTH, HEIGHT / 2), x=(WIDTH - REINF_THICKNESS) / 2, z=HEIGHT / 2)
body = s3d.join(base, left_wall, right_wall)
s3d.pocket(body, s3d.rect(WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS), depth=HEIGHT / 2 - WALL_THICKNESS, on=body.face("top"))
# The source cavity rises from the underside of each end wall, leaving its outer skins intact.
s3d.cut(body, s3d.at(s3d.box("wall void", FLANGE_THICKNESS - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), x=-WIDTH / 2 + FLANGE_THICKNESS / 2, z=HEIGHT / 2))
s3d.hole(body, VENT_HOLE_DIA, depth=HEIGHT + WALL_THICKNESS, on=s3d.grid(5, 2, VENT_SPACING, VENT_SPACING).move(x=-15, y=-5))
s3d.chamfer(body, CHAMFER)