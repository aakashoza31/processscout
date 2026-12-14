import sand3d as s3d

WIDTH = 70.0
DEPTH = 40.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 12.0
RIB_WIDTH = 5.0
RIB_DEPTH = 30.0
RIB_SPACING = 12.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 25.0
SLOT_OFFSET = 5.0
CHAMFER = 1.5
RIB_CHAMFER = 0.8
NOTCH_DEPTH = 10.0

base = s3d.extrude("Part", s3d.poly([(-33.75, -12.5), (36.25, -12.5), (36.25, 17.5), (26.25, 17.5), (26.25, 27.5), (-33.75, 27.5)]), BASE_THICKNESS)
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(6, 1, RIB_SPACING).move(x=-3.75, y=-12.5, z=BASE_THICKNESS))
base = s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER, angle=30)
s3d.chamfer(base, RIB_CHAMFER, angle=30)