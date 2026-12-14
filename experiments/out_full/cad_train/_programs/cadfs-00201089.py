import sand3d as s3d

OUTER_WIDTH = 76.2
OUTER_HEIGHT = 127.0
OUTER_DEPTH = 82.55
WALL = 6.35
CAVITY_DEPTH_CUT = 120.65
BOTTOM_THICKNESS = OUTER_HEIGHT - CAVITY_DEPTH_CUT

container = s3d.box("Grammie_container", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("cavity", OUTER_WIDTH - 2 * WALL, OUTER_DEPTH - 2 * WALL, CAVITY_DEPTH_CUT), z=BOTTOM_THICKNESS)
s3d.cut(container, cavity)
container = s3d.transform(container, rx=-90, z=OUTER_DEPTH / 2)