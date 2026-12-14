import sand3d as s3d

HEIGHT_OUT = 40
DEPTH_OUT = 80
THICKNESS = 5
LENGTH = 100
RIB_HEIGHT = 12
RIB_WIDTH = 20
FILLET_RADIUS = 2
CHAMFER_RADIUS = 1
HOLE_DIAMETER = 5
HOLE_SPACING = 40
OVERLAP = 2

rib_center_y = HEIGHT_OUT / 2 + RIB_HEIGHT / 2 - OVERLAP
outer = s3d.box("channel", DEPTH_OUT, HEIGHT_OUT, LENGTH)
inner = s3d.at(s3d.box("opening", DEPTH_OUT - THICKNESS, HEIGHT_OUT - 2 * THICKNESS, LENGTH), x=THICKNESS / 2)
s3d.cut(outer, inner)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, LENGTH), x=DEPTH_OUT / 2 + RIB_WIDTH / 2, y=rib_center_y)
s3d.join(outer, rib)
s3d.transform(outer, x=-10, y=-5)