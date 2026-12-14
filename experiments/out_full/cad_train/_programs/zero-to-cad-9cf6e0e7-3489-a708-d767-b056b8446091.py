import sand3d as s3d

BODY_D = 76
BODY_LENGTH = 43
SEAM_WIDTH = 2
SEAM_HEIGHT = 3

body = s3d.at(s3d.cylinder("drum", BODY_D, BODY_LENGTH), rx=-90)
seam = s3d.at(s3d.box("raised_seam", SEAM_WIDTH, BODY_LENGTH, SEAM_HEIGHT), x=-BODY_D / 2 + SEAM_WIDTH / 2, y=BODY_LENGTH / 2, z=0)
s3d.join(body, seam)
