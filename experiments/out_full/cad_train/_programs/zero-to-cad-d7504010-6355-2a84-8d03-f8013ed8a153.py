import sand3d as s3d
OUTER_DIAMETER = 60.0
HANDLE_LENGTH = 120.0
WALL_THICKNESS = 4.0
RECESS_DEPTH = 8.0
RECESS_WIDTH = 30.0
RECESS_HEIGHT = 20.0
THROUGH_HOLE_DIAMETER = 12.0
CHAMFER_DISTANCE = 2.0
POLYGON_SIDES = 8
outer = s3d.extrude("outer", s3d.polygon(POLYGON_SIDES, OUTER_DIAMETER), HANDLE_LENGTH)
inner = s3d.extrude("inner", s3d.polygon(POLYGON_SIDES, OUTER_DIAMETER - 2 * WALL_THICKNESS), HANDLE_LENGTH)
handle = s3d.cut(outer, inner)
# The clipped polygon vertices are the source's 2 mm cuts on the vertical corners.
s3d.chamfer(handle, CHAMFER_DISTANCE, edges="side")
# Recess enters from the negative-X-facing side, centred on the top boundary plane z=0.
recess = s3d.box("recess", RECESS_DEPTH + WALL_THICKNESS, RECESS_WIDTH, RECESS_HEIGHT)
recess = s3d.at(recess, x=-(RECESS_DEPTH + WALL_THICKNESS) / 2, y=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, z=0, ry=90)
s3d.cut(handle, recess)