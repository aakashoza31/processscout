import sand3d as s3d

ROD_RADIUS = 1.1
BASE_RADIUS = 2.2
BASE_PLANE_OFFSET = 25.0
ROD_LENGTH = 64.0
BASE_THICKNESS = 1.0

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_THICKNESS)
rod = s3d.at(s3d.cylinder("rod", 2 * ROD_RADIUS, ROD_LENGTH), z=BASE_THICKNESS)
s3d.join(base, rod)
