import sand3d as s3d

BASE_LENGTH = 60.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 20.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 6.0
RIB_SPACING = 25.0
RIB_COUNT = 2
HOLE_DIAMETER = 8.0
WASHER_OUTER_DIA = 16.0
WASHER_DEPTH = 2.0
CHAMFER_SIZE = 0.8


def rib(x):
    part = s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
    s3d.chamfer(part, CHAMFER_SIZE, edges="bottom")
    return s3d.at(part, x=x, y=15.0, z=0.0)

base = s3d.at(s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), x=-7.5, y=-3.0, z=6.0)
ribs = [rib(-12.5), rib(12.5)]
part = s3d.join(base, ribs)
s3d.hole(part, HOLE_DIAMETER, depth=RIB_HEIGHT, on=s3d.Frame((0, 18.0, 20.0)), cbore=(WASHER_OUTER_DIA, WASHER_DEPTH))