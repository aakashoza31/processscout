import sand3d as s3d
LEG_LENGTH = 80.0
LEG_THICKNESS = 15.0
LEG_WIDTH = 20.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
CHAMFER_DISTANCE = 1.0
section = s3d.poly([(-10, -10), (10, -10), (10, 5), (5, 5), (5, 10), (-10, 10)])
part = s3d.extrude("L_section", section, LEG_LENGTH)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="side")
s3d.hole(part, HOLE_DIAMETER, depth=LEG_THICKNESS + HOLE_DIAMETER, on=[s3d.Frame((10, -2.5, 20), normal=(-1, 0, 0)), s3d.Frame((10, -2.5, 60), normal=(-1, 0, 0))])
s3d.hole(part, HOLE_DIAMETER, depth=LEG_THICKNESS + HOLE_DIAMETER, on=[s3d.Frame((-2.5, 10, 20), normal=(0, -1, 0)), s3d.Frame((-2.5, 10, 60), normal=(0, -1, 0))])