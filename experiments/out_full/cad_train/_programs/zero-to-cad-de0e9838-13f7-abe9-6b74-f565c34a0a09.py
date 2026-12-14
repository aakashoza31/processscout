import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
WALL_THICKNESS = 2.5
OPEN_GAP_TOP = 45.0
OPEN_GAP_BOTTOM = 15.0
EXTRUDE_LENGTH = 70.0
HOLE_DIAMETER = 5.5
HOLE_CHAMFER = 0.5

body = s3d.box("C_profile_body", OUTER_WIDTH, OUTER_HEIGHT, EXTRUDE_LENGTH)
cavity = s3d.at(s3d.box("inner_cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, EXTRUDE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
opening = s3d.at(s3d.box("side_opening", 2 * WALL_THICKNESS, OPEN_GAP_TOP - OPEN_GAP_BOTTOM, EXTRUDE_LENGTH + WALL_THICKNESS), x=OUTER_WIDTH / 2 - WALL_THICKNESS / 2, y=(OPEN_GAP_TOP + OPEN_GAP_BOTTOM) / 2 - OUTER_HEIGHT / 2, z=0)
s3d.cut(body, opening)
hole_points = [(-OUTER_WIDTH / 2 + WALL_THICKNESS / 2, -OUTER_HEIGHT / 2 + y) for y in (12, 24, 36, 48)] + [(-OUTER_WIDTH / 2 + x, -OUTER_HEIGHT / 2 + OUTER_HEIGHT - WALL_THICKNESS / 2) for x in (20, 40)] + [(-OUTER_WIDTH / 2 + x, -OUTER_HEIGHT / 2 + WALL_THICKNESS / 2) for x in (20, 40)]
s3d.hole(body, HOLE_DIAMETER, on=hole_points, depth=WALL_THICKNESS * 2)
s3d.chamfer(body, HOLE_CHAMFER, edges="side", angle=10.0)