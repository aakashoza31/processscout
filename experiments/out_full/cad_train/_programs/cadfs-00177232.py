import sand3d as s3d

BASE_LENGTH = 50.0
BASE_WIDTH = 8.0
BASE_THICKNESS = 2.0
EAR_HEIGHT = 9.22
EAR_WIDTH_BOTTOM = 3.0
EAR_WIDTH_TOP = 2.0
EAR_END_LENGTH = 5.0

LEFT_WIDTH = -BASE_WIDTH / 2
RIGHT_WIDTH = BASE_WIDTH / 2
LEFT_EAR_INNER = LEFT_WIDTH + EAR_WIDTH_BOTTOM
RIGHT_EAR_INNER = RIGHT_WIDTH - EAR_WIDTH_BOTTOM
LEFT_EAR_TOP_INNER = LEFT_WIDTH + 1.0
RIGHT_EAR_TOP_INNER = RIGHT_WIDTH - 1.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
left_profile = s3d.poly([
    (-BASE_THICKNESS, LEFT_WIDTH),
    (-BASE_THICKNESS, LEFT_EAR_INNER),
    (-EAR_HEIGHT, LEFT_EAR_TOP_INNER),
    (-EAR_HEIGHT, LEFT_WIDTH + 1.0),
])
right_profile = s3d.poly([
    (-BASE_THICKNESS, RIGHT_EAR_INNER),
    (-BASE_THICKNESS, RIGHT_WIDTH),
    (-EAR_HEIGHT, RIGHT_WIDTH),
    (-EAR_HEIGHT, RIGHT_EAR_TOP_INNER),
])
left_tool = s3d.at(s3d.extrude("LeftEar", left_profile, EAR_END_LENGTH), ry=90)
right_tool = s3d.at(s3d.extrude("RightEar", right_profile, EAR_END_LENGTH), ry=90)
frames = s3d.grid(2, 1, BASE_LENGTH - EAR_END_LENGTH)
left_ears = s3d.at(left_tool, on=frames, x=-EAR_END_LENGTH/2)
right_ears = s3d.at(right_tool, on=frames, x=-EAR_END_LENGTH/2)
main = s3d.join(base, left_ears, right_ears)
