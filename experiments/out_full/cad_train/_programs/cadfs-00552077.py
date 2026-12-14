import sand3d as s3d

OUTER_RADIUS = 8.0
RIM_INNER_RADIUS = 6.5
HUB_RADIUS = 2.0
BORE_RADIUS = 0.85
SPOKE_HALF_WIDTH = 0.875
THICKNESS = 1.5
FILLET_RADIUS = 0.6

wheel = s3d.cylinder("Wheel", OUTER_RADIUS * 2, THICKNESS)
opening = s3d.cylinder("Rim opening", RIM_INNER_RADIUS * 2, THICKNESS * 2)
s3d.cut(wheel, opening)
horizontal = s3d.box("Horizontal spoke", OUTER_RADIUS * 2, SPOKE_HALF_WIDTH * 2, THICKNESS)
vertical = s3d.box("Vertical spoke", SPOKE_HALF_WIDTH * 2, OUTER_RADIUS * 2, THICKNESS)
hub = s3d.cylinder("Hub", HUB_RADIUS * 2, THICKNESS)
s3d.join(wheel, horizontal, vertical, hub)
s3d.hole(wheel, BORE_RADIUS * 2)
s3d.fillet(wheel, FILLET_RADIUS, edges="all")