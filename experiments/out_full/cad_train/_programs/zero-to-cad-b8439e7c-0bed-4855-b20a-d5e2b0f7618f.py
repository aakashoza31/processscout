import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
THICKNESS = 8.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0
RIB_COUNT = 3
EDGE_FILLET = 2.0
CHAMFER = 1.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET_FROM_EDGE = 10.0
HOLE_PATTERN_SPACING = 30.0
NOTCH_RADIUS = 6.0

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH, r=EDGE_FILLET), THICKNESS)
base = s3d.chamfer(base, CHAMFER, edges="bottom")
notch = s3d.at(s3d.cylinder("notch", 2 * NOTCH_RADIUS, THICKNESS), x=-WIDTH / 2 + NOTCH_RADIUS + 2.0)
base = s3d.cut(base, notch)
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, DEPTH), RIB_HEIGHT)
ribs = [s3d.at(s3d.copy(rib), x=-WIDTH / 2 + (index + 1) * RIB_SPACING, z=THICKNESS) for index in range(RIB_COUNT)]
s3d.delete(rib)
base = s3d.join(base, ribs)
base = s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_PATTERN_SPACING).move(x=-WIDTH / 2 + HOLE_OFFSET_FROM_EDGE), depth=THICKNESS + RIB_HEIGHT)
