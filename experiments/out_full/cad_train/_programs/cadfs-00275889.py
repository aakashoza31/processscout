import sand3d as s3d
DEPTH = 25
WIDTH = 91.25
HEIGHT = 29.86
# Centred sketch vertices in millimetres; rounded to 0.01 mm from the source profile.
part = s3d.extrude("profile", s3d.rect(WIDTH, HEIGHT), DEPTH)
top_notch = s3d.poly([(-3.58, 14.93), (-1.70, 7.91), (5.46, 7.91), (3.58, 14.93)])
bottom_notch = s3d.poly([(-8.63, -14.93), (-3.58, 3.92), (5.46, 3.92), (10.52, -14.93)])
left_opening = s3d.poly([(-42.03, 11.19), (-42.03, -11.19), (-12.54, -11.19), (-5.68, 11.19)])
right_opening = s3d.poly([(41.15, 11.19), (41.15, -11.44), (13.39, -11.44), (7.32, 11.19)])
top_tool = s3d.extrude("top notch", top_notch, DEPTH)
bottom_tool = s3d.extrude("bottom notch", bottom_notch, DEPTH)
left_tool = s3d.extrude("left opening", left_opening, DEPTH)
right_tool = s3d.extrude("right opening", right_opening, DEPTH)
s3d.cut(part, top_tool, bottom_tool, left_tool, right_tool)