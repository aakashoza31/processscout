import sand3d as s3d
import math

RAIL_LENGTH = 80.0
OUTER_WIDTH = 30.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
GROOVE_ANGLE = 60.0
GROOVE_DEPTH = 5.0
WEB_THICKNESS = 2.5
FILLET_RADIUS = 1.5
CHAMFER_DIST = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_EDGE_OFFSET = 5.0

groove_width = 2 * GROOVE_DEPTH * math.tan(math.radians(GROOVE_ANGLE) / 2)
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
web_height = inner_height - 1.0
web_z_offset = -(OUTER_HEIGHT / 2 - WALL_THICKNESS - web_height / 2)

rail = s3d.at(s3d.box("Rail", RAIL_LENGTH, OUTER_WIDTH, OUTER_HEIGHT), z=OUTER_HEIGHT / 2)
s3d.chamfer(rail, CHAMFER_DIST, angle=30)
web = s3d.at(s3d.box("Web", RAIL_LENGTH, WEB_THICKNESS, web_height), z=OUTER_HEIGHT / 2 + web_z_offset)
s3d.join(rail, web)
groove_profile = s3d.poly([(-groove_width / 2, 0), (0, GROOVE_DEPTH), (groove_width / 2, 0)])
groove = s3d.extrude("Groove cutter", groove_profile, RAIL_LENGTH, on=s3d.Frame((0, 0, OUTER_HEIGHT - GROOVE_DEPTH), normal=(1, 0, 0)))
s3d.cut(rail, groove)
s3d.hole(rail, HOLE_DIAMETER, on=[(-RAIL_LENGTH / 2 + HOLE_EDGE_OFFSET, 0), (RAIL_LENGTH / 2 - HOLE_EDGE_OFFSET, 0)], depth=OUTER_WIDTH + 2 * WALL_THICKNESS)
