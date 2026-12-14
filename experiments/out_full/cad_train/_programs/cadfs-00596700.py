import sand3d as s3d

STATION_SPACING = 5
SECTION_RADII = [1.5, 7.5, 10.5, 12, 13, 13.5, 14]

sections = [s3d.at(s3d.circle(2 * radius), z=30 - i * STATION_SPACING) for i, radius in enumerate(SECTION_RADII)]
loft = s3d.loft("Loft", *sections, follow=True)
