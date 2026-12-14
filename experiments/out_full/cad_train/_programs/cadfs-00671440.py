import sand3d as s3d
OUTER_RADIUS = 18.0
WALL_INNER_RADIUS = 17.0
OPENING_RADIUS = 13.47
BASE_HEIGHT = 7.0
UPPER_LIP_HEIGHT = 1.0
RADIAL_TAB_HEIGHT = 7.0
TAB_COUNT = 6
TAB_WIDTH = 1.0
PIN_RADIUS = 1.1
PIN_HEIGHT = 1.8
PIN_FILLET = 0.45
EDGE_FILLET = 1.0
body = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), BASE_HEIGHT)
s3d.hole(body, WALL_INNER_RADIUS * 2)
lip = s3d.extrude("Inner lip", s3d.circle(OUTER_RADIUS * 2), UPPER_LIP_HEIGHT, on=s3d.Frame((0, 0, BASE_HEIGHT)))
s3d.hole(lip, OPENING_RADIUS * 2)
s3d.join(body, lip)
tab_length = WALL_INNER_RADIUS - OPENING_RADIUS
tab_center_radius = (WALL_INNER_RADIUS + OPENING_RADIUS) / 2
frames = s3d.ring(TAB_COUNT, tab_center_radius, start=90)
tabs = s3d.at(s3d.extrude("Radial tab", s3d.rect(tab_length, TAB_WIDTH), RADIAL_TAB_HEIGHT), on=frames, z=0, rz=0)
s3d.join(body, tabs)
pins = s3d.at(s3d.cylinder("Raised pin", PIN_RADIUS * 2, PIN_HEIGHT), on=s3d.ring(TAB_COUNT, OUTER_RADIUS, start=90), z=BASE_HEIGHT)
s3d.join(body, pins)
s3d.fillet(body, PIN_FILLET, edges="all")