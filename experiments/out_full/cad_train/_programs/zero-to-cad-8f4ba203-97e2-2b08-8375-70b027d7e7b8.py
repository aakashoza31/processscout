import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_WIDTH = 8.0
FRAME_HEIGHT = 12.0
WEB_HEIGHT = FRAME_HEIGHT + 2.0
HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.5
ARM_LENGTH = BASE_LENGTH / 2 - FRAME_WIDTH / 2

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
bar_x = s3d.at(s3d.extrude("cross x", s3d.rect(BASE_LENGTH, FRAME_WIDTH), FRAME_HEIGHT), z=BASE_THICKNESS)
bar_y = s3d.at(s3d.extrude("cross y", s3d.rect(FRAME_WIDTH, BASE_WIDTH), FRAME_HEIGHT), z=BASE_THICKNESS)
part = s3d.join(base, bar_x, bar_y)
s3d.chamfer(part, CHAMFER_SIZE, edges="top", angle=30)

def web(x, y, sx, sy):
    a = sx * (FRAME_WIDTH / 2)
    b = sy * (FRAME_WIDTH / 2)
    profile = s3d.poly([(a, b), (a + sx * ARM_LENGTH / 4, b), (a, b + sy * ARM_LENGTH / 4)])
    return s3d.at(s3d.extrude("web", profile, WEB_HEIGHT), x=x, y=y, z=BASE_THICKNESS)

webs = [web(0, 0, 1, 1), web(0, 0, -1, 1), web(0, 0, 1, -1), web(0, 0, -1, -1)]
s3d.join(part, *webs)
s3d.hole(part, HOLE_DIAMETER, on=[(12, 0), (24, 0), (-12, 0), (-24, 0), (0, 12), (0, 24), (0, -12), (0, -24)])