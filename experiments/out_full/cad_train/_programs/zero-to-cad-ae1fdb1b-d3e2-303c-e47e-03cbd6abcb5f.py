import sand3d as s3d
L = 80
W = 40
H = 20
CIRCLE_RADIUS = 8
CHAMFER_DIST = 2
FILLET_RADIUS = 1.5
SLOT_WIDTH = 6
SLOT_LENGTH = W - 12
HOLE_DIA = 4
RIB_WIDTH = 5
RIB_HEIGHT = H / 2
RIB_THICKNESS = 3
RIB_OVERLAP = 0.01
HOLE_OFFSET = L / 3
base = s3d.box("Base", L, W, H)
s3d.hole(base, CIRCLE_RADIUS * 2)
s3d.hole(base, HOLE_DIA, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), H + 2 * CHAMFER_DIST, both=True)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DIST, angle=45, edges="top")
s3d.fillet(base, FILLET_RADIUS, edges="side")

def rib(y):
    return s3d.at(s3d.box("End rib", RIB_THICKNESS + RIB_OVERLAP, RIB_HEIGHT, RIB_WIDTH), x=L / 2 + RIB_THICKNESS / 2 - RIB_OVERLAP / 2, y=y, z=-RIB_WIDTH / 2)
ribs = [rib(H / 4), rib(3 * H / 4)]
other = [s3d.transform(s3d.copy(r), mirror="x") for r in ribs]
s3d.join(base, ribs, other)