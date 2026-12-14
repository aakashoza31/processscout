import sand3d as s3d

HUB_RADIUS = 30.0
HUB_THICKNESS = 10.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 8.0
RIB_LENGTH = 25.0
RIB_CHAMFER = 1.0
RIB_OVERLAP = 0.5
HUB_HOLE_DIAMETER = 4.0
NUM_HUB_HOLES = 6
RIB_HOLE_DIAMETER = 3.0
NUM_RIBS = 4

hub = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_THICKNESS)
s3d.hole(hub, HUB_HOLE_DIAMETER, on=s3d.ring(NUM_HUB_HOLES, HUB_RADIUS * 0.6))

def make_rib():
    section = s3d.poly([(0, -RIB_WIDTH / 2), (RIB_THICKNESS, -RIB_WIDTH / 2), (RIB_THICKNESS + RIB_HEIGHT, 0), (RIB_THICKNESS, RIB_WIDTH / 2), (0, RIB_WIDTH / 2)])
    rib = s3d.extrude("Rib", section, RIB_LENGTH)
    s3d.chamfer(rib, RIB_CHAMFER, edges="side")
    rib = s3d.at(rib, rx=90, rz=90, x=HUB_RADIUS - RIB_OVERLAP, z=HUB_THICKNESS / 2)
    s3d.hole(rib, RIB_HOLE_DIAMETER, on=s3d.Frame((RIB_LENGTH / 2, 0, 0), normal=(1, 0, 0)))
    return rib

rib = make_rib()
ribs = s3d.at(s3d.copy(rib), on=s3d.ring(NUM_RIBS, 0))
s3d.join(hub, ribs)