import sand3d as s3d

OUTER_RADIUS = 40.0
FLANGE_THICKNESS = 8.0
OUTER_WALL_THICKNESS = 4.0
CENTRAL_HOLE_RADIUS = 6.0
GAP_BETWEEN_WALLS = 2.0
INNER_WALL_THICKNESS = 4.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
TAP_HOLE_DIAMETER = 5.0
TAP_HOLE_DEPTH = 10.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 4.0
RIB_COUNT = 4
RIB_OVERLAP = 0.5
BOSS_OVERLAP = 0.5

outer_wall_inner_radius = OUTER_RADIUS - OUTER_WALL_THICKNESS
inner_wall_outer_radius = CENTRAL_HOLE_RADIUS + GAP_BETWEEN_WALLS + INNER_WALL_THICKNESS
radial_gap = outer_wall_inner_radius - inner_wall_outer_radius
rib_length = radial_gap + 2 * RIB_OVERLAP
rib_center_x = (inner_wall_outer_radius + outer_wall_inner_radius) / 2
inner_wall_inner_radius = CENTRAL_HOLE_RADIUS + GAP_BETWEEN_WALLS

wheel = s3d.extrude("wheel", s3d.circle(2 * OUTER_RADIUS), FLANGE_THICKNESS)
s3d.chamfer(wheel, CHAMFER_SIZE, edges="top bottom", angle=30)
s3d.hole(wheel, 2 * outer_wall_inner_radius)
inner = s3d.extrude("inner wall", s3d.circle(2 * inner_wall_outer_radius), FLANGE_THICKNESS)
s3d.hole(inner, 2 * inner_wall_inner_radius)
s3d.join(wheel, inner)
rib_x = s3d.at(s3d.box("radial rib x", rib_length, RIB_THICKNESS, FLANGE_THICKNESS), x=rib_center_x)
rib_y = s3d.at(s3d.box("radial rib y", rib_length, RIB_THICKNESS, FLANGE_THICKNESS), x=rib_center_x, rz=90)
s3d.join(wheel, rib_x, rib_y)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top bottom", angle=30)
boss = s3d.at(boss, z=FLANGE_THICKNESS - BOSS_OVERLAP)
s3d.join(wheel, boss)
s3d.hole(wheel, TAP_HOLE_DIAMETER, depth=TAP_HOLE_DEPTH, on=(0, 0, FLANGE_THICKNESS + BOSS_HEIGHT))