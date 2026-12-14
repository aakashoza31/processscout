import sand3d as s3d

JAW_LENGTH = 80.0
FOOT_WIDTH = 30.0
FOOT_THICKNESS = 10.0
HEAD_RADIUS = 12.0
HEAD_HEIGHT = 8.0

LOFT_HEIGHT = JAW_LENGTH - HEAD_HEIGHT

jaw = s3d.loft("Jaw",
    s3d.at(s3d.rect(FOOT_WIDTH, FOOT_THICKNESS), z=0),
    s3d.at(s3d.circle(HEAD_RADIUS * 2), z=LOFT_HEIGHT),
    s3d.at(s3d.circle(HEAD_RADIUS * 2), z=JAW_LENGTH),
    follow=True)
s3d.scale(jaw, (1, 24 / 25.01, 80 / 80.5))