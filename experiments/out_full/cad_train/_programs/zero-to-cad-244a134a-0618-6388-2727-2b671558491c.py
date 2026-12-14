import sand3d as s3d

OUTER_RADIUS = 30.0
HEIGHT = 60.0
OUTER_WALL_THICKNESS = 6.0
GAP_BETWEEN_WALLS = 4.0
INNER_WALL_THICKNESS = 2.0
PIN_GROOVE_HEIGHT = 15.0
PIN_GROOVE_WIDTH = 8.0
PIN_GROOVE_DEPTH = OUTER_WALL_THICKNESS - 1.0
BASE_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
RIB_WIDTH = 4.0

INNER_CAVITY_RADIUS = OUTER_RADIUS - OUTER_WALL_THICKNESS - GAP_BETWEEN_WALLS
INNER_WALL_OUTER_RADIUS = INNER_CAVITY_RADIUS + INNER_WALL_THICKNESS
TOTAL_THICKNESS = OUTER_WALL_THICKNESS + GAP_BETWEEN_WALLS + INNER_WALL_THICKNESS

outer = s3d.extrude("outer wall", s3d.circle(OUTER_RADIUS * 2), HEIGHT)
inner_void = s3d.extrude("outer cavity", s3d.circle((OUTER_RADIUS - OUTER_WALL_THICKNESS) * 2), HEIGHT)
outer = s3d.cut(outer, inner_void)
s3d.fillet(outer, BASE_FILLET_RADIUS, edges="bottom")
inner_wall = s3d.extrude("inner wall", s3d.circle(INNER_WALL_OUTER_RADIUS * 2), HEIGHT)
inner_cavity = s3d.extrude("inner cavity", s3d.circle(INNER_CAVITY_RADIUS * 2), HEIGHT)
inner_wall = s3d.cut(inner_wall, inner_cavity)
outer = s3d.join(outer, inner_wall)
rib = s3d.extrude("radial rib", s3d.rect(TOTAL_THICKNESS, RIB_WIDTH), HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(3, INNER_CAVITY_RADIUS + TOTAL_THICKNESS / 2), z=HEIGHT / 2)
outer = s3d.join(outer, ribs)
groove = s3d.box("pin groove", PIN_GROOVE_DEPTH, PIN_GROOVE_WIDTH, PIN_GROOVE_HEIGHT)
groove = s3d.at(groove, y=-(OUTER_RADIUS - OUTER_WALL_THICKNESS / 2) - PIN_GROOVE_WIDTH / 2, z=HEIGHT - PIN_GROOVE_HEIGHT)
outer = s3d.cut(outer, groove)
s3d.hole(outer, MOUNT_HOLE_DIAMETER, depth=HEIGHT, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))