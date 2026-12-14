import sand3d as s3d
import math

OUTER_FLAT_DISTANCE = 70.0
TOTAL_DEPTH = 40.0
WALL_THICKNESS = 2.0
SLOT_FLAT_DISTANCE = 30.0
SLOT_DEPTH = 8.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0

outer_radius = OUTER_FLAT_DISTANCE / 2
inner_radius = outer_radius - WALL_THICKNESS / math.cos(math.pi / 6)
outer = s3d.extrude("hexagonal body", s3d.polygon(6, OUTER_FLAT_DISTANCE), TOTAL_DEPTH)
s3d.chamfer(outer, CHAMFER_SIZE, edges="side")
cavity = s3d.extrude("interior cavity", s3d.polygon(6, 2 * inner_radius), TOTAL_DEPTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.chamfer(cavity, CHAMFER_SIZE, edges="side")
s3d.cut(outer, cavity)
slot = s3d.extrude("top hex recess", s3d.polygon(6, SLOT_FLAT_DISTANCE), SLOT_DEPTH + WALL_THICKNESS + 1.0)
slot = s3d.at(slot, z=TOTAL_DEPTH - SLOT_DEPTH)
s3d.chamfer(slot, CHAMFER_SIZE, edges="side")
s3d.cut(outer, slot)
s3d.hole(outer, MOUNT_HOLE_DIA, on=[(MOUNT_HOLE_OFFSET, 0), (-MOUNT_HOLE_OFFSET, 0), (0, MOUNT_HOLE_OFFSET), (0, -MOUNT_HOLE_OFFSET)])