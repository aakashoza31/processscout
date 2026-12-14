import sand3d as s3d
import math

DISK_RADIUS = 10
HOLE_RADIUS = 1.6
BAR_WIDTH = 7.5
DEPTH = 5.842
BAR_LENGTH = 50
# Rounded-to-0.01 mm diagonal-arm endpoint pairs from the source sketch.
DIAGONAL_ARMS = [
    ((-21.15, -13.91), (16.10, 19.45)),
    ((-21.61, 12.91), (16.69, -18.56)),
]

def arm(name, a, b):
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    length = math.sqrt(dx * dx + dy * dy)
    angle = math.degrees(math.atan2(dy, dx))
    bar = s3d.extrude(name, s3d.rect(length, BAR_WIDTH), DEPTH)
    return s3d.at(bar, x=(a[0] + b[0]) / 2, y=(a[1] + b[1]) / 2, rz=angle)

plate = s3d.cylinder("RadialPlate", DISK_RADIUS * 2, DEPTH)
arms = [
    arm("HorizontalArm", (-BAR_LENGTH / 2, 0), (BAR_LENGTH / 2, 0)),
    arm("VerticalArm", (0, -BAR_LENGTH / 2), (0, BAR_LENGTH / 2)),
    arm("DiagonalArm1", *DIAGONAL_ARMS[0]),
    arm("DiagonalArm2", *DIAGONAL_ARMS[1]),
]
s3d.join(plate, arms)
s3d.hole(plate, HOLE_RADIUS * 2, depth=DEPTH)