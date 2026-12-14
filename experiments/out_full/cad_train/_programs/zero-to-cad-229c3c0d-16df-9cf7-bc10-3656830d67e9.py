import sand3d as s3d

HUB_FLAT_DIAMETER = 80
HUB_THICKNESS = 20
POCKET_RADIUS = 25
POCKET_DEPTH = 10
RIB_HEIGHT = 5
RIB_OFFSET = 2
COUNTERSINK_ANGLE = 82
COUNTERSINK_DEPTH = 3
HOLE_DIAMETER = 3.2
MOUNTING_HOLE_RADIUS = 30
CHAMFER_DIST = 1

base = s3d.extrude("hub base", s3d.polygon(6, HUB_FLAT_DIAMETER), HUB_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
rib = s3d.at(s3d.extrude("raised rib", s3d.polygon(6, HUB_FLAT_DIAMETER + 2 * RIB_OFFSET), RIB_HEIGHT), z=HUB_THICKNESS)
s3d.chamfer(rib, CHAMFER_DIST, edges="side")
s3d.join(base, rib)
s3d.hole(base, 2 * POCKET_RADIUS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, MOUNTING_HOLE_RADIUS))