import sand3d as s3d

LATCH_WIDTH = 60.0
LATCH_HEIGHT = 30.0
LATCH_DEPTH = 15.0
CHAMFER = 0.8
SLOT_WIDTH = 5.0
SNAP_WIDTH = 8.0
SNAP_HEIGHT = 6.0
SNAP_THICKNESS = 3.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 40.0

body = s3d.box("WallMountLatch", LATCH_WIDTH, LATCH_DEPTH, LATCH_HEIGHT)
s3d.at(body, x=-2.0, y=0.75)
s3d.chamfer(body, CHAMFER)
front = s3d.Frame((-2.0, -LATCH_DEPTH / 2 + 0.75, LATCH_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
slot_frame = front.turn(rz=90)
slot = s3d.extrude("slot cutter", s3d.slot(LATCH_HEIGHT - 2 * CHAMFER, SLOT_WIDTH), LATCH_DEPTH + 2 * CHAMFER, on=slot_frame)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER, on=[front.move(x=-HOLE_SPACING / 2), front.move(x=HOLE_SPACING / 2)])
snap = s3d.box("Snap tab", SNAP_WIDTH, SNAP_THICKNESS, SNAP_HEIGHT)
s3d.at(snap, x=28.0, y=-7.5, z=12.0)
s3d.join(body, snap)