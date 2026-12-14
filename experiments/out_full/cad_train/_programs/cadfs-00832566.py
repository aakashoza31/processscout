import sand3d as s3d

OUTER_RADIUS = 50
INNER_RADIUS = 40
OUTER_DEPTH = 30
HUB_DEPTH = 25
RIM_FILLET_RADIUS = 10
HOLE_MAJOR_RADIUS = 10
HOLE_MINOR_RADIUS = 5
HOLE_CIRCLE_RADIUS = 25
CENTER_HOLE_RADIUS = 10
HOLE_COUNT = 6

rim = s3d.tube("Rim", OUTER_RADIUS * 2, INNER_RADIUS * 2, OUTER_DEPTH)
hub = s3d.at(s3d.cylinder("Hub", INNER_RADIUS * 2, HUB_DEPTH), z=(OUTER_DEPTH - HUB_DEPTH) / 2)
wheel = s3d.join(rim, hub)
s3d.fillet(wheel, RIM_FILLET_RADIUS, edges="top bottom")
oval = s3d.extrude("Oval cutter", s3d.ellipse(HOLE_MAJOR_RADIUS * 2, HOLE_MINOR_RADIUS * 2), HUB_DEPTH + 2)
ovals = s3d.at(oval, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS), z=(OUTER_DEPTH - HUB_DEPTH) / 2 - 1)
s3d.cut(wheel, ovals)
s3d.hole(wheel, CENTER_HOLE_RADIUS * 2, on=(0, 0), depth=HUB_DEPTH)
