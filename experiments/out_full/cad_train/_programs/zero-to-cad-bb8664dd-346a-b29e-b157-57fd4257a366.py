import sand3d as s3d

LID_WIDTH = 80.0
LID_DEPTH = 80.0
LID_THICKNESS = 5.0
EDGE_FILLET = 2.0
CHAMFER = 0.5
POST_RADIUS = 5.0
POST_HEIGHT = 4.0
POST_TOP_FILLET = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.5
RIB_SPACING = 20.0
FIX_HOLE_OFFSET = 20.0
FIX_HOLE_DIAMETER = 3.0
FIX_HOLE_CBORE_DIAMETER = 5.5
FIX_HOLE_CBORE_DEPTH = 2.5

lid = s3d.extrude("Lid", s3d.rect(LID_WIDTH, LID_DEPTH, r=EDGE_FILLET), LID_THICKNESS)
s3d.chamfer(lid, CHAMFER, edges="bottom")
cut_height = LID_THICKNESS + POST_HEIGHT + RIB_HEIGHT
vertical_groove = s3d.at(s3d.box("Vertical rib groove", RIB_THICKNESS, LID_DEPTH - 2 * RIB_SPACING, cut_height), z=-cut_height + RIB_HEIGHT)
s3d.cut(lid, s3d.at(vertical_groove, on=s3d.grid(3, 1, RIB_SPACING).move(x=-RIB_SPACING)))
horizontal_groove = s3d.at(s3d.box("Horizontal rib groove", LID_WIDTH - 2 * RIB_SPACING, RIB_THICKNESS, cut_height), z=-cut_height + RIB_HEIGHT)
s3d.cut(lid, s3d.at(horizontal_groove, on=s3d.grid(1, 3, 0, RIB_SPACING).move(y=-RIB_SPACING)))
s3d.hole(lid, FIX_HOLE_DIAMETER, on=[(-LID_WIDTH / 2 + FIX_HOLE_OFFSET, 0), (LID_WIDTH / 2 - FIX_HOLE_OFFSET, 0)], cbore=(FIX_HOLE_CBORE_DIAMETER, FIX_HOLE_CBORE_DEPTH))
post_profile = [(0, 0), (POST_RADIUS, 0), (POST_RADIUS, POST_HEIGHT - POST_TOP_FILLET), (POST_RADIUS - POST_TOP_FILLET + POST_TOP_FILLET * 0.707, POST_HEIGHT - POST_TOP_FILLET + POST_TOP_FILLET * 0.707), (POST_RADIUS - POST_TOP_FILLET, POST_HEIGHT), (0, POST_HEIGHT)]
post = s3d.revolve("Post", post_profile)
post = s3d.at(post, z=LID_THICKNESS)
s3d.join(lid, post)
