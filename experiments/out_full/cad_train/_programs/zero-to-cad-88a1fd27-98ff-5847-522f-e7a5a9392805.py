import sand3d as s3d
HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_HEIGHT = 20.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 8.0
RECESS_RADIUS = 12.0
RECESS_DEPTH = 10.0
HOLE_SPACING = 12.0
LATTICE_PITCH = 14.0
LATTICE_BAR_DIAMETER = 3.0
CHAMFER_DIST = 1.0

profile = s3d.poly([(-15, -10), (15, -10), (15, -2), s3d.arc(center=(15, 10), r=12, start=270, end=540), (3, 10), (-15, 10)])
body = s3d.extrude("Handle", profile, HANDLE_LENGTH)
body = s3d.at(body, x=-6, y=-6)
tool = s3d.cylinder("ThroughHole", HOLE_DIAMETER, HANDLE_WIDTH + 2 * WALL_THICKNESS)
tool = s3d.at(tool, on=s3d.Frame((6, -6, 40), normal=(1, 0, 0)))
tool2 = s3d.at(s3d.copy(tool), x=-24)
s3d.cut(body, tool, tool2)
