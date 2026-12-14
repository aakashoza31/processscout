import sand3d as s3d
import math

LENGTH = 100.0
WIDTH = 30.0
HEIGHT = 12.0
SIDE_FILLET_RADIUS = 2.0
V_GROOVE_ANGLE = 60.0
V_GROOVE_DEPTH = 4.0
V_GROOVE_WIDTH = 10.0
BLIND_HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 8.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_OFFSET = 15.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
CHAMFER_DISTANCE = 0.5
NUM_HOLES = int((LENGTH - 2 * MOUNT_HOLE_OFFSET) // MOUNT_HOLE_SPACING) + 1
POCKET_WIDTH = RIB_WIDTH + 2.0
POCKET_HEIGHT = RIB_HEIGHT + 2.0
POCKET_DEPTH = 3.0

part = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
s3d.at(part, z=HEIGHT / 2)
s3d.fillet(part, SIDE_FILLET_RADIUS, edges="side")
cut_a = s3d.box("V groove cutter A", V_GROOVE_WIDTH, V_GROOVE_DEPTH, LENGTH)
s3d.at(cut_a, z=-LENGTH / 2)
s3d.transform(cut_a, ry=V_GROOVE_ANGLE / 2)
s3d.transform(cut_a, z=HEIGHT / 2 - V_GROOVE_DEPTH / 2 + LENGTH / 2 + HEIGHT / 2)
s3d.cut(part, cut_a)
cut_b = s3d.box("V groove cutter B", V_GROOVE_WIDTH, V_GROOVE_DEPTH, LENGTH)
s3d.at(cut_b, z=-LENGTH / 2)
s3d.transform(cut_b, ry=-V_GROOVE_ANGLE / 2)
s3d.transform(cut_b, z=HEIGHT / 2 - V_GROOVE_DEPTH / 2 + LENGTH / 2 + HEIGHT / 2)
s3d.cut(part, cut_b)
s3d.hole(part, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=part.face("top"))
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 2, MOUNT_HOLE_SPACING, WIDTH - 10).move(x=-LENGTH / 2 + MOUNT_HOLE_OFFSET + (NUM_HOLES - 1) * MOUNT_HOLE_SPACING / 2))
rib = s3d.box("Underside rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
s3d.at(rib, z=0)
s3d.join(part, rib)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=part.face("top"))
s3d.chamfer(part, CHAMFER_DISTANCE, angle=30)
