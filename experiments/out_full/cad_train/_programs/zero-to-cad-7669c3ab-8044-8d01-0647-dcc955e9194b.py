import sand3d as s3d

PROFILE_WIDTH = 80.0
PROFILE_HEIGHT = 20.0
PROFILE_LENGTH = 100.0
SIDE_CHAMFER = 3.0
RIDGE_WIDTH = 30.0
RIDGE_HEIGHT = 5.0
NOTCH_WIDTH = 10.0
NOTCH_HEIGHT = RIDGE_HEIGHT * 0.8
HOLE_DIAMETER = 6.0
HOLE_SPACING = 25.0
HOLE_OFFSET_Y = 0.0

base = s3d.at(s3d.extrude("Parametric profile", s3d.rect(PROFILE_WIDTH, PROFILE_HEIGHT), PROFILE_LENGTH), x=-(PROFILE_WIDTH + RIDGE_WIDTH - 0.2) / 2)
s3d.chamfer(base, SIDE_CHAMFER, edges="top bottom")
ridge_x = PROFILE_WIDTH / 2 + RIDGE_WIDTH / 2 - 0.2 - (PROFILE_WIDTH + RIDGE_WIDTH - 0.2) / 2
notch_x = PROFILE_WIDTH / 2 + RIDGE_WIDTH - NOTCH_WIDTH / 2 - 0.2 - (PROFILE_WIDTH + RIDGE_WIDTH - 0.2) / 2
ridge = s3d.at(s3d.box("ridge", RIDGE_WIDTH, RIDGE_HEIGHT, PROFILE_LENGTH), x=ridge_x, y=0)
notch = s3d.at(s3d.box("notch cutter", NOTCH_WIDTH, NOTCH_HEIGHT, PROFILE_LENGTH + HOLE_DIAMETER), x=notch_x, y=0, z=-HOLE_DIAMETER / 2)
s3d.cut(ridge, notch)
s3d.join(base, ridge)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(x=-PROFILE_WIDTH / 2 + HOLE_SPACING + HOLE_SPACING / 2 - (PROFILE_WIDTH + RIDGE_WIDTH - 0.2) / 2, y=HOLE_OFFSET_Y))