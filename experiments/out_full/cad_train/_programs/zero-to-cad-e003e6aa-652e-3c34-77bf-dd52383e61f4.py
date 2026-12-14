import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_THICKNESS = 15.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 10.0
TAPPED_HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 2.0
OUTER_EDGE_CHAMFER = 1.0
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_OFFSET = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_LENGTH = 25.0
POCKET_MARGIN = 10.0
POCKET_DEPTH = CAP_THICKNESS - HUB_HEIGHT - 2.0

cap = s3d.extrude("Cap", s3d.circle(CAP_DIAMETER), CAP_THICKNESS)
hub = s3d.at(s3d.cylinder("Hub", HUB_DIAMETER, HUB_HEIGHT), z=CAP_THICKNESS)
s3d.join(cap, hub)
rib_center = HUB_DIAMETER / 2 + RIB_LENGTH / 2 + 2.0
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), x=rib_center, z=CAP_THICKNESS)
ribs = [s3d.at(s3d.copy(rib), rz=angle) for angle in (0, 90, 180, 270)]
s3d.join(cap, ribs)
s3d.delete(rib)
s3d.hole(cap, TAPPED_HOLE_DIAMETER, on=(0, 0), depth=HUB_HEIGHT + 2.0)
mounting_radius = CAP_DIAMETER / 2 - MOUNTING_HOLE_OFFSET
s3d.hole(cap, MOUNTING_HOLE_DIAMETER, on=s3d.ring(4, mounting_radius), depth=CAP_THICKNESS - 2.0)
cone = s3d.at(s3d.cone("Wedge cutter", CHAMFER_DISTANCE * 2, HUB_DIAMETER / 2, d2=CAP_DIAMETER), z=CAP_THICKNESS)
s3d.cut(cap, cone)
inner_pocket_width = CAP_DIAMETER - 2 * POCKET_MARGIN
pocket = s3d.box("Rear pocket cutter", inner_pocket_width, inner_pocket_width, POCKET_DEPTH)
s3d.cut(cap, pocket)
s3d.chamfer(cap, OUTER_EDGE_CHAMFER, edges="side", angle=1.0)
