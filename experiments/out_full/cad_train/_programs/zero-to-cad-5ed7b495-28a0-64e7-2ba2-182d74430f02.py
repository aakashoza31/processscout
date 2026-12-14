import sand3d as s3d

ARM_LENGTH = 80.0
BASE_WIDTH = 30.0
MID1_WIDTH = 25.0
MID2_WIDTH = 20.0
TIP_WIDTH = 40.0
PROFILE_HEIGHT = 10.0
THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 1.0

body = s3d.loft("LoftBody",
    s3d.at(s3d.rect(BASE_WIDTH, PROFILE_HEIGHT), z=0),
    s3d.at(s3d.rect(MID1_WIDTH, PROFILE_HEIGHT), z=ARM_LENGTH * 0.33),
    s3d.at(s3d.rect(MID2_WIDTH, PROFILE_HEIGHT), z=ARM_LENGTH * 0.66),
    s3d.at(s3d.rect(TIP_WIDTH, PROFILE_HEIGHT), z=ARM_LENGTH),
)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
s3d.hole(body, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)])
block = s3d.at(s3d.box("top block", TIP_WIDTH * 0.5, PROFILE_HEIGHT * 0.5, THICKNESS * 0.5), z=ARM_LENGTH)
s3d.join(body, block)