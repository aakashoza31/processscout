import sand3d as s3d

SIDE = 42.0
RADIUS = SIDE / 2.0
LENGTH = 4441.0
START_OFFSET = 25.0

rod = s3d.at(s3d.cylinder("rod", SIDE, LENGTH), rx=0, ry=90, x=START_OFFSET + LENGTH / 2.0)
