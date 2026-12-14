import sand3d as s3d

JAW_LENGTH = 80
JAW_HEIGHT = 20
JAW_THICKNESS = 10
SHOULDER_HEIGHT = 5
STEP_EXTRA = 4
COUNTERBORE_DIAMETER = 8
COUNTERBORE_DEPTH = 6
HOLE_DIAMETER = 3
CHAMFER_SIZE = 0.5

jaw = s3d.extrude("jaw", s3d.poly([(-7, -12.5), (3, -12.5), (3, 7.5), (7, 7.5), (7, 12.5), (-7, 12.5)], chamfer=CHAMFER_SIZE), JAW_LENGTH)
s3d.hole(jaw, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=s3d.Frame((7, 0, JAW_LENGTH / 3), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(jaw, HOLE_DIAMETER, on=[s3d.Frame((0, -35/6, 20), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 5/6, 20), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, -35/6, 40), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 5/6, 40), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, -35/6, 60), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 5/6, 60), normal=(1, 0, 0), up=(0, 0, 1))])