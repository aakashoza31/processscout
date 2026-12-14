import sand3d as s3d

HUB_RADIUS = 15.0
HUB_LENGTH = 30.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 8.0
GROOVE_START_Z = HUB_LENGTH * 0.4
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 25.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 4.0

hub = s3d.at(s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_LENGTH), rx=-90, y=-HUB_LENGTH / 2, z=HUB_RADIUS)
s3d.fillet(hub, FILLET_RADIUS, edges=["top", "bottom"])
s3d.hole(hub, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, -HUB_LENGTH / 2), (HOLE_SPACING / 2, -HUB_LENGTH / 2)])
s3d.pocket(hub, s3d.circle(COUNTERBORE_DIAMETER), depth=COUNTERBORE_DEPTH, on=hub.face("top").move(x=HUB_RADIUS / 2))
hub = s3d.transform(hub, x=-0.0243, z=-0.0122)