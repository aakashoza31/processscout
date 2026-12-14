import sand3d as s3d

OUTER_RADIUS = 18.923
INNER_RADIUS = 2.54
DEPTH = 2.794
CENTER_OFFSET = 2.17

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.at(ring, y=CENTER_OFFSET)