import sand3d as s3d
import math

PLATE_RADIUS = 35.71
THICKNESS = 25.4
EAR_HALF_WIDTH = 8.03
EAR_CENTER_Y = 48.25
TAB_CENTER_X = 41.79
TAB_CENTER_RADIUS = 48.25
TAB_RADIUS = 12.7
SMALL_HOLE_RADIUS = 4.2
CENTER_BORE_RADIUS = 9.14
COUNTERBORE_RADIUS = 13.93
COUNTERBORE_DEPTH = 12.7
RING_OUTER_RADIUS = 31.56
RING_INNER_RADIUS = 26.12
RING_DEPTH = 25.4

ear_stem_height = EAR_CENTER_Y - math.sqrt(PLATE_RADIUS**2 - EAR_HALF_WIDTH**2)
body = s3d.cylinder("Body", 2 * PLATE_RADIUS, THICKNESS)
stem = s3d.at(s3d.box("Top ear stem", 2 * EAR_HALF_WIDTH, EAR_CENTER_Y - ear_stem_height, THICKNESS), y=(EAR_CENTER_Y + ear_stem_height) / 2)
crown = s3d.at(s3d.cylinder("Top ear crown", 2 * EAR_HALF_WIDTH, THICKNESS), y=EAR_CENTER_Y)
tab = s3d.at(s3d.cylinder("Side tab", 2 * TAB_RADIUS, THICKNESS), x=TAB_CENTER_X, y=-TAB_CENTER_RADIUS / 2)
tabs = s3d.transform(s3d.copy(tab), mirror="x")
s3d.join(body, stem, crown, tab, tabs)
s3d.hole(body, 2 * SMALL_HOLE_RADIUS, on=[(0, EAR_CENTER_Y), (-TAB_CENTER_X, -TAB_CENTER_RADIUS / 2), (TAB_CENTER_X, -TAB_CENTER_RADIUS / 2)])
s3d.hole(body, 2 * CENTER_BORE_RADIUS)
s3d.hole(body, 2 * COUNTERBORE_RADIUS, depth=COUNTERBORE_DEPTH, on=s3d.Frame((0, 0, THICKNESS)))
ring = s3d.tube("Back ring", 2 * RING_OUTER_RADIUS, 2 * RING_INNER_RADIUS, RING_DEPTH)
ring = s3d.at(ring, z=-RING_DEPTH)
s3d.join(body, ring)
s3d