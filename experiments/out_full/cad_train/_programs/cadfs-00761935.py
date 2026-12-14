import sand3d as s3d

CENTER_OUTER_RADIUS = 14.2875
CENTER_HOLE_RADIUS = 11.0236
SATELLITE_OUTER_RADIUS = 11.1125
SATELLITE_HOLE_RADIUS = 10.08
SATELLITE_SPACING = 30.48
PLATE_THICKNESS = 6.35
PLATE_OFFSET = 25.4
WEB_WIDTH = 10.08

centres = s3d.ring(5, SATELLITE_SPACING, start=90)
body = s3d.extrude("plate", s3d.circle(CENTER_OUTER_RADIUS * 2), PLATE_THICKNESS)
lobes = s3d.at(s3d.cylinder("lobe", SATELLITE_OUTER_RADIUS * 2, PLATE_THICKNESS), on=centres)
s3d.join(body, lobes)
web = s3d.extrude("web", s3d.rect(SATELLITE_SPACING, WEB_WIDTH), PLATE_THICKNESS)
s3d.join(body, s3d.at(web, on=s3d.ring(5, SATELLITE_SPACING / 2, start=90)))
s3d.hole(body, CENTER_HOLE_RADIUS * 2)
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, SATELLITE_HOLE_RADIUS * 2), PLATE_THICKNESS + 2)
hex_tool = s3d.at(hex_tool, z=-1)
hex_tools = s3d.at(hex_tool, on=centres.turn(rz=30))
s3d.cut(body, hex_tools)
s3d.at(body, z=PLATE_OFFSET)