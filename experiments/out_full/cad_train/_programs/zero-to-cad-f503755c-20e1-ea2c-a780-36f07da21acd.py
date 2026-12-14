import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
HEIGHT = 20.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 10.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 12.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 12.0
FILLET_RADIUS = 2.0

base = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
rib_y = WIDTH / 2 - RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, SLOT_WIDTH + 4.0, RIB_HEIGHT), y=rib_y, z=HEIGHT)
s3d.join(base, rib)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, HEIGHT + 2 * (FILLET_RADIUS + 1.0)), y=-(WIDTH / 2 - SLOT_DEPTH / 2), z=-(FILLET_RADIUS + 1.0))
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=s3d.Frame((0, rib_y, HEIGHT + RIB_HEIGHT)), depth=HOLE_DEPTH)
s3d.fillet(base, FILLET_RADIUS, edges="top")