import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
RAISED_HEIGHT = 10.0
LEG_WIDTH = 10.0
LEG_LENGTH = 30.0
CHAMFER_BOTTOM = 0.5

base = s3d.extrude("BasePlate", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_BOTTOM), BASE_THICKNESS)
vertical_leg = s3d.at(s3d.box("VerticalLeg", LEG_WIDTH, LEG_LENGTH, RAISED_HEIGHT), x=BASE_LENGTH / 2 - LEG_WIDTH / 2, y=BASE_WIDTH / 2 - LEG_WIDTH / 2, z=BASE_THICKNESS)
horizontal_leg = s3d.at(s3d.box("HorizontalLeg", LEG_LENGTH, LEG_WIDTH, RAISED_HEIGHT), x=BASE_LENGTH / 2 - LEG_LENGTH / 2, y=BASE_WIDTH / 2 - LEG_WIDTH / 2, z=BASE_THICKNESS)
s3d.join(base, vertical_leg, horizontal_leg)