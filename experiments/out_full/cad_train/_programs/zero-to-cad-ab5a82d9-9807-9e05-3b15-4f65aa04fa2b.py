import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_OUTER_DIA = 60.0
FRAME_INNER_DIA = 48.0
FRAME_HEIGHT = 15.0
SHELL_THICKNESS = 2.0
SHELL_HEIGHT = 8.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 5.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
frame = s3d.extrude("frame", s3d.polygon(8, FRAME_OUTER_DIA), FRAME_HEIGHT, on=base.face("top"))
frame = s3d.at(frame, rz=22.5)
opening = s3d.extrude("opening", s3d.polygon(8, FRAME_INNER_DIA), FRAME_HEIGHT, on=base.face("top"))
opening = s3d.at(opening, rz=22.5)
s3d.cut(frame, opening)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(8, FRAME_OUTER_DIA / 2))
shell = s3d.tube("shell", FRAME_INNER_DIA + 2 * SHELL_THICKNESS, FRAME_INNER_DIA, SHELL_HEIGHT)
shell = s3d.at(shell, z=BASE_THICKNESS + FRAME_HEIGHT)
s3d.join(base, shell)
