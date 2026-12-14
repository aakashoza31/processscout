import sand3d as s3d

BASE_RADIUS = 20.0
TOP_WIDTH = 40.0
OVERALL_HEIGHT = 60.0
NUM_STEPS = 5

loft = s3d.loft("Loft",
    s3d.at(s3d.circle(BASE_RADIUS * 2), z=0),
    s3d.at(s3d.rect(TOP_WIDTH / 4, TOP_WIDTH / 4), z=OVERALL_HEIGHT / 4),
    s3d.at(s3d.rect(TOP_WIDTH / 2, TOP_WIDTH / 2), z=OVERALL_HEIGHT / 2),
    s3d.at(s3d.rect(3 * TOP_WIDTH / 4, 3 * TOP_WIDTH / 4), z=3 * OVERALL_HEIGHT / 4),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_WIDTH), z=OVERALL_HEIGHT),
    follow=True)