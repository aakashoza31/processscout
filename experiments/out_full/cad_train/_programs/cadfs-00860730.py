import sand3d as s3d
OUTER_RADIUS = 26.5
OUTER_WALL_INNER_RADIUS = 25.5
HUB_OUTER_RADIUS = 5.5
HUB_INNER_RADIUS = 4.5
WEB_THICKNESS = 1.0
WEB_COUNT = 3
PART_HEIGHT = 30.0
EXTRUDE_OFFSET = 25.0
outer_rim = s3d.extrude("Outer rim", s3d.circle(OUTER_RADIUS * 2), PART_HEIGHT)
s3d.hole(outer_rim, OUTER_WALL_INNER_RADIUS * 2)
outer_rim = s3d.at(outer_rim, z=EXTRUDE_OFFSET)
hub = s3d.extrude("Central hub", s3d.circle(HUB_OUTER_RADIUS * 2), PART_HEIGHT)
s3d.hole(hub, HUB_INNER_RADIUS * 2)
hub = s3d.at(hub, z=EXTRUDE_OFFSET)
web_length = OUTER_WALL_INNER_RADIUS - HUB_OUTER_RADIUS
web_center_radius = (OUTER_WALL_INNER_RADIUS + HUB_OUTER_RADIUS) / 2
web = s3d.box("Radial web", web_length, WEB_THICKNESS, PART_HEIGHT)
frames = s3d.ring(WEB_COUNT, web_center_radius, start=90)
webs = s3d.at(web, z=EXTRUDE_OFFSET, on=frames)
outer_rim = s3d.join(outer_rim, hub, webs)
