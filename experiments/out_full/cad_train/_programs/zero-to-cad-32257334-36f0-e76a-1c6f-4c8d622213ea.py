import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 5.0
BASE_CORNER_RADIUS = 3.0
CLAMP_ARM_LENGTH = 55.0
CLAMP_ARM_HEIGHT = 20.0
HINGE_PIN_DIAMETER = 5.0
HINGE_SOCKET_DIAMETER = 6.0
HINGE_PIN_LENGTH = BASE_THICKNESS + 4.0
SPRING_POCKET_DIAMETER = 8.0
SPRING_POCKET_DEPTH = 4.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_SPACING = 50.0
BOLT_OFFSET_Y = 15.0
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
arm_x = -BASE_WIDTH / 2
arm_y = -CLAMP_ARM_HEIGHT / 2
crown = s3d.spline([(arm_x, arm_y + CLAMP_ARM_HEIGHT - 5.0), (arm_x + CLAMP_ARM_LENGTH / 2, arm_y + CLAMP_ARM_HEIGHT), (arm_x + CLAMP_ARM_LENGTH, arm_y + CLAMP_ARM_HEIGHT - 5.0)], tangents=((CLAMP_ARM_LENGTH, 10), (CLAMP_ARM_LENGTH, -10)))
arm_profile = s3d.poly([(arm_x, arm_y), (arm_x, arm_y + CLAMP_ARM_HEIGHT - 5.0), crown, (arm_x + CLAMP_ARM_LENGTH, arm_y)])
arm = s3d.extrude("ClampArm", arm_profile, BASE_THICKNESS, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.hole(arm, HINGE_SOCKET_DIAMETER, depth=BASE_THICKNESS + 2.0, on=(arm_x + HINGE_SOCKET_DIAMETER / 2, 0))
s3d.pocket(arm, s3d.circle(SPRING_POCKET_DIAMETER), depth=SPRING_POCKET_DEPTH, on=s3d.Frame((arm_x + CLAMP_ARM_LENGTH / 2, 0, BASE_THICKNESS * 2)))
s3d.join(base, arm)
s3d.hole(base, BOLT_HOLE_DIAMETER, on=s3d.grid(2, 1, BOLT_SPACING).move(y=BOLT_OFFSET_Y))
pin = s3d.cylinder("HingePin", HINGE_PIN_DIAMETER, HINGE_PIN_LENGTH)
pin = s3d.at(pin, x=arm_x + HINGE_PIN_DIAMETER / 2, z=BASE_THICKNESS / 2)
s3d.chamfer(pin, CHAMFER_DISTANCE, angle=30)
s3d.join(base, pin)