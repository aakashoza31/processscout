import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_WIDTH = 15.0
FRAME_HEIGHT = 10.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
SPACING = 30.0
OFFSETS = [-SPACING, -SPACING / 3, SPACING / 3, SPACING]

base = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
horizontal_arm = s3d.at(s3d.box("Horizontal arm", BASE_LENGTH, FRAME_WIDTH, FRAME_HEIGHT), z=BASE_THICKNESS)
vertical_arm = s3d.at(s3d.box("Vertical arm", FRAME_WIDTH, BASE_WIDTH, FRAME_HEIGHT), z=BASE_THICKNESS)
part = s3d.join(base, horizontal_arm, vertical_arm)
s3d.chamfer(part, CHAMFER_SIZE, edges="side")
s3d.hole(part, HOLE_DIAMETER, on=[(x, y) for x in OFFSETS for y in OFFSETS])