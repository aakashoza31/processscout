import sand3d as s3d

STRAIGHT_LENGTH = 100.0
PROFILE_HEIGHT = 20.0
END_RADIUS = 10.0
HOLE_RADIUS = 2.5
EXTRUSION_DEPTH = 25.0
EXTRUSION_OFFSET = 25.0

profile = s3d.rect(STRAIGHT_LENGTH, PROFILE_HEIGHT)
body = s3d.extrude("Part", profile, EXTRUSION_DEPTH)
body = s3d.at(body, z=EXTRUSION_OFFSET)
end = s3d.at(s3d.cylinder("rounded end", 2 * END_RADIUS, EXTRUSION_DEPTH), x=STRAIGHT_LENGTH / 2, z=EXTRUSION_OFFSET)
s3d.join(body, end)
s3d.hole(body, 2 * HOLE_RADIUS, on=(STRAIGHT_LENGTH / 2, 0))