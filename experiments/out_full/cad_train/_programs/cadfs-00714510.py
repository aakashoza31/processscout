import sand3d as s3d

LENGTH = 609.6
FLANGE_WIDTH = 38.1
FLANGE_THICKNESS = 3.175
HOLE_RADIUS = 4.7625
HOLE_HEIGHT = 19.05
END_TAPER = 38.1
HOLE_INSET = 45.99

section = s3d.poly([(0, -FLANGE_WIDTH / 2), (0, FLANGE_WIDTH / 2), (-FLANGE_WIDTH, FLANGE_WIDTH / 2), (-FLANGE_WIDTH, FLANGE_WIDTH / 2 - FLANGE_THICKNESS), (-FLANGE_THICKNESS, FLANGE_WIDTH / 2 - FLANGE_THICKNESS), (-FLANGE_THICKNESS, -FLANGE_WIDTH / 2)])
part = s3d.extrude("angle", section, LENGTH)
part = s3d.at(part, x=-LENGTH / 2, ry=90)
left_cut_profile = s3d.poly([(-LENGTH / 2 - 1, 0), (-LENGTH / 2 + END_TAPER, 0), (-LENGTH / 2 - 1, FLANGE_WIDTH + 1)])
left_tool = s3d.extrude("left_end_cut", left_cut_profile, FLANGE_WIDTH + 2)
left_tool = s3d.at(left_tool, rx=90, y=FLANGE_WIDTH / 2 + 1)
right_cut_profile = s3d.poly([(LENGTH / 2 + 1, 0), (LENGTH / 2 - END_TAPER, 0), (LENGTH / 2 + 1, FLANGE_WIDTH + 1)])
right_tool = s3d.extrude("right_end_cut", right_cut_profile, FLANGE_WIDTH + 2)
right_tool = s3d.at(right_tool, rx=90, y=FLANGE_WIDTH / 2 + 1)
s3d.cut(part, left_tool, right_tool)
hole_frames = [s3d.Frame((-LENGTH / 2 + HOLE_INSET, FLANGE_WIDTH / 2, HOLE_HEIGHT), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((LENGTH / 2 - HOLE_INSET, FLANGE_WIDTH / 2, HOLE_HEIGHT), normal=(0, 1, 0), up=(0, 0, 1))]
s3d.hole(part, HOLE_RADIUS * 2, on=hole_frames)