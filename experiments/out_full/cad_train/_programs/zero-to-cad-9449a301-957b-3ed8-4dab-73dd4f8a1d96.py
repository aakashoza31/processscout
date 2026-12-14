import sand3d as s3d
OUTER_RADIUS = 50
HEIGHT = 80
WALL_THICKNESS = 4
RIB_RADIUS = 20
RIB_HEIGHT = 30
VENT_HOLE_DIA = 5
VENT_HOLE_COUNT = 12
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.3
outer = s3d.cylinder("Housing", 2 * OUTER_RADIUS, HEIGHT)
inner = s3d.at(s3d.cylinder("Inner cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
rib = s3d.at(s3d.cylinder("Central rib", 2 * RIB_RADIUS, RIB_HEIGHT), z=HEIGHT - RIB_HEIGHT)
s3d.join(outer, rib)
s3d.hole(outer, VENT_HOLE_DIA, on=s3d.ring(VENT_HOLE_COUNT, OUTER_RADIUS - WALL_THICKNESS / 2))