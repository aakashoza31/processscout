import sand3d as s3d

CAM_LENGTH = 80.0
CAM_WIDTH = 40.0
CAM_THICKNESS = 15.0
ECCENTRIC_RADIUS = 12.0
ECCENTRIC_OFFSET_X = -CAM_LENGTH / 4
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 1.0
POCKET_DEPTH = 5.0
POCKET_WIDTH = 10.0
POCKET_HEIGHT = CAM_THICKNESS - 4.0

cam = s3d.box("Cam", CAM_LENGTH, CAM_WIDTH, CAM_THICKNESS)
s3d.chamfer(cam, CHAMFER_SIZE, edges="side", angle=45)
eccentric = s3d.at(s3d.cylinder("eccentric", 2 * ECCENTRIC_RADIUS, CAM_THICKNESS), x=ECCENTRIC_OFFSET_X, z=CAM_THICKNESS / 2)
s3d.join(cam, eccentric)
s3d.hole(cam, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
pocket = s3d.box("pocket", POCKET_DEPTH + 2, POCKET_WIDTH, POCKET_HEIGHT)
pocket = s3d.at(pocket, x=CAM_LENGTH / 2 - POCKET_DEPTH + 0.5, z=CAM_THICKNESS - 2)
s3d.cut(cam, pocket)