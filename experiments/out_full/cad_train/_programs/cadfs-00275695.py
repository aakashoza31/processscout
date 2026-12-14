import sand3d as s3d

BASE_RADIUS = 40
BASE_THICKNESS = 3
WALL_OUTER_RADIUS = 28
WALL_INNER_RADIUS = 25
WALL_HEIGHT = 16
RAISED_DETAIL_HEIGHT = 4
RADIAL_SLOT_HALF_WIDTH = 5
RADIAL_SLOT_INNER = 17
RADIAL_SLOT_OUTER = 30
MOUNTING_HOLE_OFFSET = 22
MOUNTING_HOLE_RADIUS = 4
WALL_HOLE_RADIUS = 1.75

base = s3d.extrude("base", s3d.circle(BASE_RADIUS * 2), BASE_THICKNESS)
wall = s3d.at(s3d.extrude("wall", s3d.circle(WALL_OUTER_RADIUS * 2), WALL_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, wall)
s3d.hole(base, WALL_INNER_RADIUS * 2, depth=WALL_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS + WALL_HEIGHT)))
slot_depth = RADIAL_SLOT_OUTER - RADIAL_SLOT_INNER
slot_center = (RADIAL_SLOT_OUTER + RADIAL_SLOT_INNER) / 2
slot = s3d.at(s3d.box("radial slot", slot_depth, RADIAL_SLOT_HALF_WIDTH * 2, WALL_HEIGHT + 2), x=slot_center, z=1)
slots = s3d.at(slot, on=s3d.ring(4, 0))
s3d.cut(base, slots)
s3d.delete(slot)
s3d.hole(base, MOUNTING_HOLE_RADIUS * 2, depth=BASE_THICKNESS + WALL_HEIGHT, on=s3d.ring(4, MOUNTING_HOLE_OFFSET).move(z=BASE_THICKNESS + WALL_HEIGHT))
s3d.chamfer(base, 1, edges="all", angle=35)
