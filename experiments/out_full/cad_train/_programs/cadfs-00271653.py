import sand3d as s3d

OUTER_RADIUS = 39
RIM_INNER_RADIUS = 36
PLATE_HEIGHT = 4
RIM_HEIGHT = 2
TOTAL_HEIGHT = PLATE_HEIGHT + RIM_HEIGHT
LUG_OFFSET = 30
LUG_OUTER_RADIUS = 5
LUG_HOLE_RADIUS = 2
LUG_HEIGHT = 5
LUG_COUNT = 4

plate = s3d.revolve("Plate", [(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, TOTAL_HEIGHT), (RIM_INNER_RADIUS, TOTAL_HEIGHT), (RIM_INNER_RADIUS, PLATE_HEIGHT), (0, PLATE_HEIGHT)])
lug_profile = s3d.circle(2 * LUG_OUTER_RADIUS)
lug = s3d.extrude("Lug", lug_profile, LUG_HEIGHT)
s3d.hole(lug, 2 * LUG_HOLE_RADIUS)
lugs = s3d.at(lug, on=s3d.grid(2, 2, 2 * LUG_OFFSET, 2 * LUG_OFFSET))
s3d.join(plate, lugs)