import sand3d as s3d
BASE_WIDTH = 60.0
BASE_HEIGHT = 15.0
BASE_DEPTH = 50.0
ARCH_LEFT = 20.0
ARCH_RIGHT = 60.0
ARCH_CENTER_X = 40.0
ARCH_CENTER_Y = 35.0
OUTER_RADIUS = 20.0
HOLE_RADIUS = 10.0
ARCH_DEPTH = 20.0
base = s3d.at(s3d.box("Base", BASE_WIDTH, BASE_HEIGHT, BASE_DEPTH), y=-20)
profile = s3d.poly([(-10, -27.5), (30, -27.5), (30, 7.5), s3d.arc(center=(10, 7.5), r=OUTER_RADIUS, start=0, end=180), (-10, 7.5)])
arch = s3d.extrude("OuterArch", profile, ARCH_DEPTH)
s3d.hole(arch, 2 * HOLE_RADIUS, on=(10, 7.5))
s3d.join(base, arch)