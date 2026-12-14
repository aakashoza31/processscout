import sand3d as s3d
LEG_WIDTH = 40.0
LEG_LENGTH = 70.0
LEG_THICKNESS = 10.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 8.0
RIB_LENGTH = 50.0
RIB_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 8
PATTERN_RADIUS = 20.0
CHAMFER_DISTANCE = 1.0
base = s3d.extrude("base", s3d.poly([(-25, -30), (15, -30), (15, -20), (25, -20), (25, 50), (-15, 50), (-15, -20), (-25, -20)]), PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), x=-20, y=-25, z=PLATE_THICKNESS)
s3d.join(base, rib)
side = s3d.Frame((0, 15, PLATE_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, PATTERN_RADIUS, on=side))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")