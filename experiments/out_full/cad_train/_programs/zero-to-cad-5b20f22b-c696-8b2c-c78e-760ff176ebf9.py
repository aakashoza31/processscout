import sand3d as s3d
import math

BASE_WIDTH = 80
BASE_HEIGHT = 20
LOFT_OFFSET = 40
TOP_HEIGHT = 15
LOFT_ROTATION = -10
GROOVE_WIDTH = 12
GROOVE_DEPTH = 8
GROOVE_EXTRUDE = 20

angle = math.radians(LOFT_ROTATION)
y_shift = (LOFT_OFFSET + TOP_HEIGHT / 2 * math.sin(angle)) / 2
base = s3d.loft("Loft",
    s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT), on=s3d.Frame((0, y_shift, BASE_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))),
    s3d.at(s3d.rect(BASE_WIDTH, TOP_HEIGHT), on=s3d.Frame((0, y_shift - LOFT_OFFSET, BASE_HEIGHT / 2), normal=(0, -math.cos(angle), math.sin(angle)), up=(0, -math.sin(angle), math.cos(angle))))
)
groove = s3d.at(s3d.box("GrooveCutter", GROOVE_WIDTH + BASE_WIDTH / 1000, GROOVE_DEPTH, GROOVE_EXTRUDE), x=BASE_WIDTH / 2 - GROOVE_WIDTH / 2 + BASE_WIDTH / 2000, y=y_shift, z=GROOVE_EXTRUDE / 2)
s3d.cut(base, groove)