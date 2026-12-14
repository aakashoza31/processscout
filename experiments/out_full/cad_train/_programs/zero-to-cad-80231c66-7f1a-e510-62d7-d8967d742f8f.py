import sand3d as s3d

HUB_DIAMETER = 80.0
HUB_LENGTH = 30.0
SHAFT_DIAMETER = 20.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 2.0
SET_SCREW_DIAMETER = 6.0
SET_SCREW_HEAD_DIAMETER = 10.0
SET_SCREW_DEPTH = 8.0
SET_SCREW_COUNTER_DEPTH = 4.0
CHAMFER_DISTANCE = 0.8
BOLT_HOLE_DIAMETER = 4.0
BOLT_CIRCLE_RADIUS = 30.0
BOLT_COUNT = 4
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
RIB_HEIGHT = HUB_LENGTH - 2 * WALL_THICKNESS

hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_LENGTH)
s3d.fillet(hub, FILLET_RADIUS, edges="top bottom")
s3d.hole(hub, SHAFT_DIAMETER)

# Radial set-screw counterbore and pilot, cut from the +X side.
side = s3d.Frame((HUB_DIAMETER / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
s3d.pocket(hub, s3d.circle(SET_SCREW_HEAD_DIAMETER), depth=SET_SCREW_COUNTER_DEPTH, on=side.move(z=SET_SCREW_COUNTER_DEPTH / 2))
s3d.hole(hub, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=side.move(z=SET_SCREW_COUNTER_DEPTH / 2))
s3d.chamfer(hub, CHAMFER_DISTANCE)

s3d.hole(hub, BOLT_HOLE_DIAMETER, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_RADIUS))


def rib(angle):
    piece = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
    return s3d.at(piece, x=SHAFT_DIAMETER / 2 + WALL_THICKNESS / 2, z=WALL_THICKNESS, rz=angle)

ribs = [rib(angle) for angle in (0, 90, 180, 270)]
s3d.join(hub, ribs)