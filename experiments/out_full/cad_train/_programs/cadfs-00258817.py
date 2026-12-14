import sand3d as s3d

SECTION_SPACING = 25.4
BASE_RADIUS = 40.57
LOWER_NECK_RADIUS = 16.51
UPPER_NECK_RADIUS = 7.62
TOP_RADIUS = 5.92
SECTION_COUNT = 4

loft = s3d.loft("Loft",
    s3d.at(s3d.circle(2 * BASE_RADIUS), z=0),
    s3d.at(s3d.circle(2 * LOWER_NECK_RADIUS), z=SECTION_SPACING),
    s3d.at(s3d.circle(2 * UPPER_NECK_RADIUS), z=2 * SECTION_SPACING),
    s3d.at(s3d.circle(2 * TOP_RADIUS), z=(SECTION_COUNT - 1) * SECTION_SPACING))