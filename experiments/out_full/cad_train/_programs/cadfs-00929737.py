import sand3d as s3d

FLANGE_RADIUS = 25.0
POST_RADIUS = 13.75
FLANGE_THICKNESS = 7.0
BASE_HEIGHT = 25.0
POST_HEIGHT = 78.0
HOLE_DIAMETER = 4.5
COUNTERBORE_DIAMETER = 8.25
COUNTERBORE_DEPTH = 4.5
RIM_FILLET_RADIUS = 1.0

# The three nonuniform hole centres are preserved to 0.01 mm.
HOLE_CENTRES = [(13.38, 11.28), (-16.46, 5.94), (3.09, -17.23)]

part = s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS)
part = s3d.at(part, z=0)
part = s3d.fillet(part, RIM_FILLET_RADIUS, edges="top")
post = s3d.cylinder("post", 2 * POST_RADIUS, POST_HEIGHT)
post = s3d.at(post, z=0)
s3d.join(part, post)
s3d.hole(part, HOLE_DIAMETER, on=HOLE_CENTRES, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))