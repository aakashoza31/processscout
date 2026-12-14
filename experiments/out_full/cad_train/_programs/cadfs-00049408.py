import sand3d as s3d

ROD_LENGTH = 914.4
ROD_RADIUS = 6.35
rod = s3d.at(s3d.cylinder("ExtrudedCircle", 2 * ROD_RADIUS, ROD_LENGTH), ry=90, x=0, z=ROD_LENGTH / 2)