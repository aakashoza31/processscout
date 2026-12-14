import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
COLLAR_WIDTH = 20.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 4.0
HOLE_DIAMETER = 5.0
EXTERNAL_FILLET_RADIUS = 0.8

collar = s3d.cylinder("collar", OUTER_DIAMETER, COLLAR_WIDTH)
s3d.hole(collar, INNER_DIAMETER)
s3d.fillet(collar, EXTERNAL_FILLET_RADIUS, edges="top bottom")
radial_plane = s3d.Frame(normal=(1, 0, 0))
hole_frames = s3d.ring(3, (INNER_DIAMETER + OUTER_DIAMETER) / 4, on=radial_plane)
s3d.hole(collar, HOLE_DIAMETER, on=hole_frames)