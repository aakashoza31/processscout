import sand3d as s3d

INNER_RADIUS = 20
OUTER_RADIUS = 45
BASE_HEIGHT = 12
PROTRUSION_HEIGHT = 8
TOTAL_HEIGHT = BASE_HEIGHT + PROTRUSION_HEIGHT
POCKET_MARGIN = 2
POCKET_WIDTH = 6
POCKET_DEPTH = 4
HOLE_DIAMETER = 4
HOLE_OFFSET = 12
RIB_WIDTH = 6
RIB_HEIGHT = 2
RIB_DEPTH = 5

ring = s3d.extrude("ring", s3d.circle(OUTER_RADIUS * 2), BASE_HEIGHT)
s3d.hole(ring, INNER_RADIUS * 2)
boss = s3d.extrude("boss", s3d.circle(INNER_RADIUS * 2), TOTAL_HEIGHT)
s3d.join(ring, boss)
pocket_outer_radius = OUTER_RADIUS - POCKET_MARGIN
pocket_inner_radius = pocket_outer_radius - POCKET_WIDTH
pocket = s3d.extrude("pocket", s3d.circle(pocket_outer_radius * 2), POCKET_DEPTH)
s3d.hole(pocket, pocket_inner_radius * 2)
s3d.cut(ring, s3d.at(pocket, z=BASE_HEIGHT - POCKET_DEPTH))
s3d.hole(ring, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH)
rib = s3d.at(rib, x=INNER_RADIUS + (OUTER_RADIUS - INNER_RADIUS) / 2, z=BASE_HEIGHT / 2)
s3d.join(ring, rib)