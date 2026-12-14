import sand3d as s3d

CENTER_HEIGHT = 10.165
MAJOR_RADIUS = 4.0
MINOR_RADIUS = 0.9

profile = s3d.at(s3d.ellipse(2 * MINOR_RADIUS, 2 * MAJOR_RADIUS), x=CENTER_HEIGHT)
body = s3d.revolve("RevolvedEllipse", profile)
body = s3d.transform(body, ry=90, z=CENTER_HEIGHT + MINOR_RADIUS)
