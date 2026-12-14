import sand3d as s3d

HALF_WIDTH = 2.0
HALF_LENGTH = 6.0
PAD_INNER_Y = 1.0
PAD_OUTER_Y = 3.5
BASE_THICKNESS = 0.5
PAD_THICKNESS = 0.3

base = s3d.box("Base", 2 * HALF_WIDTH, 2 * HALF_LENGTH, BASE_THICKNESS)
negative_pad = s3d.at(s3d.box("Raised region 1", 2 * HALF_WIDTH, HALF_LENGTH - PAD_INNER_Y, PAD_THICKNESS), y=-(HALF_LENGTH + PAD_INNER_Y) / 2, z=BASE_THICKNESS)
positive_pad = s3d.at(s3d.box("Raised region 2", 2 * HALF_WIDTH, PAD_OUTER_Y - PAD_INNER_Y, PAD_THICKNESS), y=(PAD_INNER_Y + PAD_OUTER_Y) / 2, z=BASE_THICKNESS)
s3d.join(base, negative_pad, positive_pad)