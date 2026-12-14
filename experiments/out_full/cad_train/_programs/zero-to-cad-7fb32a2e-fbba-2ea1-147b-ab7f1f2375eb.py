import sand3d as s3d

HOLE_RADIUS = 5.0
OUTER_RADIUS = 20.0
GROOVE_DEPTH = 4.0
COLLAR_WIDTH = 12.0
GROOVE_WIDTH = 6.0
CHAMFER_DIST = 1.5
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET_ANGLE = 30.0
POCKET_WIDTH = 6.0
POCKET_HEIGHT = 4.0
POCKET_DEPTH = 2.0

half_width = COLLAR_WIDTH / 2
half_groove = GROOVE_WIDTH / 2
mount_radius = (HOLE_RADIUS + OUTER_RADIUS) / 2

collar = s3d.revolve("collar", [
    (HOLE_RADIUS, -half_width),
    (OUTER_RADIUS, -half_width),
    (OUTER_RADIUS, -half_groove),
    (OUTER_RADIUS - GROOVE_DEPTH, -half_groove),
    (OUTER_RADIUS - GROOVE_DEPTH, half_groove),
    (OUTER_RADIUS, half_groove),
    (OUTER_RADIUS, half_width),
    (HOLE_RADIUS, half_width),
])
collar = s3d.at(collar, z=half_width)
s3d.hole(collar, MOUNT_HOLE_DIAMETER, on=s3d.ring(2, mount_radius, start=MOUNT_HOLE_OFFSET_ANGLE))
bevel_tool = s3d.extrude("bevel_tool", s3d.poly([
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, CHAMFER_DIST),
    (OUTER_RADIUS - CHAMFER_DIST, 0),
]), CHAMFER_DIST * 2)
bevel_tool = s3d.at(bevel_tool, y=-CHAMFER_DIST, z=COLLAR_WIDTH - CHAMFER_DIST, rx=90)
s3d.cut(collar, bevel_tool)