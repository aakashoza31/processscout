import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
PENTAGON_OUTER_RADIUS = 30.0
FRAME_WALL_THICKNESS = 2.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 5.0
STAR_RADIUS = 20.0
CHAMFER_DISTANCE = 0.5
BASE_CORNER_RADIUS = 1.5
FRAME_OUTER_CIRCUMRADIUS = PENTAGON_OUTER_RADIUS / 2
FRAME_INNER_CIRCUMRADIUS = (PENTAGON_OUTER_RADIUS - FRAME_WALL_THICKNESS) / 2

base = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
outer = s3d.polygon(5, FRAME_OUTER_CIRCUMRADIUS * 2)
inner = s3d.polygon(5, FRAME_INNER_CIRCUMRADIUS * 2)
outer_ring = s3d.extrude("Frame outer", outer, FRAME_HEIGHT, taper=CHAMFER_DISTANCE / FRAME_HEIGHT)
outer_ring = s3d.at(outer_ring, z=BASE_THICKNESS)
inner_tool = s3d.extrude("Frame opening", inner, FRAME_HEIGHT)
inner_tool = s3d.at(inner_tool, z=BASE_THICKNESS)
s3d.cut(outer_ring, inner_tool)
s3d.join(base, outer_ring)
pocket = s3d.extrude("Pocket tool", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH)
pocket = s3d.at(pocket, z=BASE_THICKNESS + FRAME_HEIGHT - POCKET_DEPTH)
s3d.cut(base, pocket)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(5, STAR_RADIUS).move(z=BASE_THICKNESS + FRAME_HEIGHT - POCKET_DEPTH))