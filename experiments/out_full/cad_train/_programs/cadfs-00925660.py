import sand3d as s3d

HOLE_RADIUS = 11
LOBE_RADIUS = 15
CENTER_SPACING = 30
EXTRUSION_DEPTH = 7
EXTRUSION_OFFSET = 25
LOBE_COUNT = 6
JOIN_OVERLAP = 0.001
SOLID_RADIUS = LOBE_RADIUS + JOIN_OVERLAP

plate = s3d.cylinder("central lobe", SOLID_RADIUS * 2, EXTRUSION_DEPTH)
lobes = s3d.at(s3d.cylinder("outer lobe", SOLID_RADIUS * 2, EXTRUSION_DEPTH), on=s3d.ring(LOBE_COUNT, CENTER_SPACING), z=0)
s3d.join(plate, lobes)
s3d.hole(plate, HOLE_RADIUS * 2, on=[s3d.Frame(), *s3d.ring(LOBE_COUNT, CENTER_SPACING)])
s3d.at(plate, z=EXTRUSION_OFFSET)