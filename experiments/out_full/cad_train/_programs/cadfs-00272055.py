import sand3d as s3d

WIDTH = 101.6
HEIGHT = 76.2
BASE_DEPTH = 50.8
WEDGE_TIP_X = 76.2
WEDGE_ROOT_HALF_HEIGHT = 12.7
WEDGE_DEPTH = 25.4

base = s3d.box("Base", WIDTH, BASE_DEPTH, HEIGHT)
s3d.at(base, x=-WEDGE_TIP_X / 2, z=0)
wedge_profile = s3d.poly([(0, -WEDGE_ROOT_HALF_HEIGHT), (WEDGE_TIP_X - WIDTH / 2, -HEIGHT / 2), (WEDGE_TIP_X - WIDTH / 2, HEIGHT / 2), (0, WEDGE_ROOT_HALF_HEIGHT)])
wedge = s3d.extrude("Wedge", wedge_profile, WEDGE_DEPTH)
s3d.at(wedge, x=WIDTH / 2 - WEDGE_TIP_X / 2, y=0, z=HEIGHT / 2, rx=90)
s3d.join(base, wedge)