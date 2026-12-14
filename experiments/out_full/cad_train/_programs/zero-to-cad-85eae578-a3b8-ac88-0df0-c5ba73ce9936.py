import sand3d as s3d
import math
OUTER_DIAMETER = 80
LENGTH = 80
WALL_THICKNESS = 5
RIB_WIDTH = 6
RIB_HEIGHT = LENGTH * 0.4
RIB_THICKNESS = 4
SLOT_WIDTH = 10
SLOT_HEIGHT = 30
DOWEL_HOLE_DIAMETER = 6
POCKET_DIAMETER = 15
POCKET_DEPTH = WALL_THICKNESS - 1
CHAMFER_SIZE = 0.3
outer_radius = OUTER_DIAMETER / 2
inner_radius_start = outer_radius - WALL_THICKNESS
inner_radius_end = inner_radius_start - 2
body = s3d.cylinder("result", OUTER_DIAMETER, LENGTH)
s3d.cut(body, s3d.cone("inner taper", inner_radius_start * 2, LENGTH, d2=inner_radius_end * 2))
flange = s3d.cylinder("flange", OUTER_DIAMETER + 20, WALL_THICKNESS)
s3d.join(body, flange)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
rib = s3d.at(rib, x=outer_radius + RIB_THICKNESS / 2, z=LENGTH / 2 - RIB_HEIGHT / 2)
s3d.join(body, rib)
slot_depth = outer_radius * 2
slot_center_x = outer_radius - WALL_THICKNESS / 2 + slot_depth / 2
slot = s3d.box("slot", slot_depth, SLOT_WIDTH, SLOT_HEIGHT)
slot = s3d.at(slot, x=slot_center_x, z=LENGTH / 2 - SLOT_HEIGHT / 2)
s3d.cut(body, slot)
hole_depth = outer_radius * 2
hole = s3d.cylinder("dowel hole", DOWEL_HOLE_DIAMETER, hole_depth)
hole = s3d.at(hole, x=0, z=LENGTH / 2, ry=90)
s3d.cut(body, hole)
pocket = s3d.cylinder("pocket", POCKET_DIAMETER, POCKET_DEPTH)
pocket = s3d.at(pocket, x=inner_radius_start / 2, y=LENGTH / 2)
s3d.cut(body, pocket)
s3d.chamfer(body, CHAMFER_SIZE, angle=5)
