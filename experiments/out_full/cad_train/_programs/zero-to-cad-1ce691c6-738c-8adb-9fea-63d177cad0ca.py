import sand3d as s3d

OVERALL_LENGTH = 100
OVERALL_HEIGHT = 60
FLANGE_WIDTH = 30
FLANGE_THICKNESS = 8
WEB_THICKNESS = 8
CHAMFER_SIZE = 2
MOUNT_HOLE_DIAMETER = 8
MOUNT_HOLE_SPACING = 40
MOUNT_HOLE_OFFSET = 15
THROUGH_HOLE_DIAMETER = 20

profile = s3d.poly([(-15, -30), (15, -30), (15, -22), (7, -22), (7, 22), (15, 22), (15, 30), (-15, 30)], chamfer=CHAMFER_SIZE)
part = s3d.extrude("ParametricBracket", profile, OVERALL_LENGTH)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=[(0, -20), (0, 0), (0, 20)])
through_frame = s3d.Frame((0, 0, OVERALL_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(part, THROUGH_HOLE_DIAMETER, on=through_frame)