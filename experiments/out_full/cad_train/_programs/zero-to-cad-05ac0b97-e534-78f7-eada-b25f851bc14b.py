import sand3d as s3d

HUB_RADIUS = 15.0
HUB_LENGTH = 20.0
ARM_LENGTH = 30.0
ARM_WIDTH = 12.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
RIB_DEPTH = 3.0
RIB_LENGTH = 9.0
CENTRAL_HOLE_DIAM = 6.0

main_radius = HUB_RADIUS + ARM_LENGTH
body = s3d.at(s3d.cylinder("main_body", 2 * main_radius, ARM_WIDTH), z=4)
hub = s3d.cylinder("hub", 2 * HUB_RADIUS, HUB_LENGTH)
s3d.join(body, hub)
ribs = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(4, main_radius - RIB_DEPTH / 2), z=10)
s3d.join(body, ribs)
s3d.hole(body, CENTRAL_HOLE_DIAM, on=body.face("top"), depth=HUB_LENGTH / 2)
