import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
EDGE_RADIUS = 10.0
SPLIT_GAP_WIDTH = 5.0
STUD_DIAMETER = 10.0
STUD_HEIGHT = 12.0
STUD_OFFSET_X = 20.0
STUD_OFFSET_Y = 15.0
CHAMFER_DISTANCE = 1.0

half_length = PLATE_LENGTH / 2
half_shift = SPLIT_GAP_WIDTH / 2
plate_profile = s3d.rect(half_length, PLATE_WIDTH, r=EDGE_RADIUS)
left = s3d.extrude("left half", plate_profile, PLATE_THICKNESS)
right = s3d.extrude("right half", plate_profile, PLATE_THICKNESS)
left = s3d.at(left, x=-half_length / 2 - half_shift, z=STUD_HEIGHT - PLATE_THICKNESS / 2 + PLATE_THICKNESS / 4)
right = s3d.at(right, x=half_length / 2 + half_shift, z=STUD_HEIGHT - PLATE_THICKNESS / 2 + PLATE_THICKNESS / 4)
studs = s3d.at(s3d.cylinder("mounting studs", STUD_DIAMETER, STUD_HEIGHT), x=-PLATE_LENGTH / 2 + STUD_OFFSET_X - half_shift, y=STUD_OFFSET_Y, z=0)
other_stud = s3d.at(s3d.copy(studs), y=-STUD_OFFSET_Y)
s3d.join(left, studs, other_stud)
s3d.chamfer(left, CHAMFER_DISTANCE, angle=30)
s3d.chamfer(right, CHAMFER_DISTANCE, angle=30)
s3d.merge(left, right)