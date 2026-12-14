import sand3d as s3d

BASE_HALF_WIDTH = 25
BASE_WIDTH = 2 * BASE_HALF_WIDTH
APEX_HEIGHT = 75

pyramid = s3d.extrude("LoftedSquarePyramid", s3d.rect(BASE_WIDTH, BASE_WIDTH), APEX_HEIGHT, taper=18.43)
