import sand3d as s3d

LEVER_LENGTH = 90
LEVER_HEIGHT = 20
PROFILE_RADIUS = 5
CHAMFER_SIZE = 2
BASE_HOLE_DIAMETER = 8
BASE_HOLE_SPACING = 30
BASE_CYLINDER_LENGTH = 15
BASE_CYLINDER_RADIUS = BASE_HOLE_SPACING / 2 + 5
RIB_WIDTH = 8
RIB_THICKNESS = 4
RIB_OFFSET = 12

lever_path = s3d.spline([(-44.78, 0, 20), (-8.78, 10, 20), (45.22, 0, 20)], tangents=((18, 5, 0), (27, -5, 0)))
lever = s3d.sweep("lever", s3d.circle(PROFILE_RADIUS * 2), lever_path)
s3d.chamfer(lever, CHAMFER_SIZE, edges="end")
base = s3d.at(s3d.cylinder("base", BASE_CYLINDER_RADIUS * 2, BASE_CYLINDER_LENGTH), x=-44.78, y=0, z=20, ry=90)
s3d.hole(base, BASE_HOLE_DIAMETER, on=s3d.grid(1, 2, 0, BASE_HOLE_SPACING, on=s3d.Frame((-37.28, 0, 20), normal=(1, 0, 0))))
s3d.join(base, lever)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS * 5, 2 * PROFILE_RADIUS + 4), x=0.22, y=LEVER_HEIGHT * 0.25, z=13)
s3d.join(base, rib)